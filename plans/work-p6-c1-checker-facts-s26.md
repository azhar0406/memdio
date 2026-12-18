# P6 C1 — live verification of the checker facts in `work-p6-c1-link-audit-s26.md` (s26)

**Task:** verify, live and read-only, the checker invocation, exit code and baseline counts asserted in
`plans/work-p6-c1-link-audit-s26.md` (6,767 B, mtime 12:53Z).
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence or fixture
edit; no file inside the repo created or moved; no Git mutation; no test, build, benchmark or network.
Checker output was confined to `/home/node/tmp/opencode/` (outside the repo). Commands used:
`sha256sum`, `python3`, `.venv/bin/python`, `head/wc`, `stat`, `git rev-parse/status/log/diff --cached`,
`grep`, `sed`, plus a module-import analysis of the checker's own `check_root`.
**Capture:** 2026-12-17T13:37–13:41Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only ` M status.md` among tracked files.

---

## 0. Verdict

**REPRODUCED.** Every checker fact asserted in `plans/work-p6-c1-link-audit-s26.md` holds live:
the invocation runs as written, the exit code is **2**, and the baseline is **890 relative links /
`OK=531` / `WARN=0` / `FAIL=359`** — byte-for-byte the same counters as the audit's own captured JSON
(12:52:03Z). The audit's evidence files still exist and match its tables.

Two **non-material** defects were found, both in wording only:

1. **Mislabelled comparison column.** The §3 table attributes all "flat ✓" rows to "s23/s24/s25
   baseline". That is true of **s24 live3/s25** (890/531/0/359) but **not** of the s23 frozen baseline
   (218/132/86, `plans/phase6-link-baseline-s23.md:12`) or the s24 mid-tree recheck (436/264/172,
   `plans/work-p6-link-baseline-recheck-s24.md:18–19`). The sentence "the strict baseline at HEAD is
   unchanged" must be read as "unchanged since s24 live3/s25".
2. **Snapshot decomposition under-described.** The 258 snapshot FAILs are **three** copies of 86
   (101 + 86 + 86 + 86 = 359), the third being a nested tree, not two trees
   (`plans/work-p6-link-check-live-s25.md:51–57`).

Neither changes a count, the exit code, or the audit's C1 conclusion.

---

## 1. Identity of the tool (as claimed vs live)

| Claim in the audit | Live result |
|---|---|
| Checker `scripts/check_relative_links.py` sha256 `889a3ee37d7caacb31b90aca98cf19bccf9386fa12a9b1e645731a07c9c173e6` | **match** (`sha256sum`) |
| Python 3.11.2 | **match** (`python3 --version`); `.venv/bin/python` is a symlink to `/usr/bin/python3`, same 3.11.2 |
| Same checker identity as the s25 baseline | **match** — the same sha is recorded in `plans/work-p6-link-check-live-s25.md`, which also records 890/531/0/359 at `:22,:29,:86–87` |
| `--root`, `--strict`, `--json` are supported flags | **match** — `scripts/check_relative_links.py:221–223` |
| Exit-code contract: 0 clean, 2 broken (or WARN under `--strict`), 3 usage error | **match** — script docstring `:15–19` |
| Checker tracked and unmodified | **match** — `git status --porcelain -- scripts/check_relative_links.py` empty; last commit touching it `ad91c42` |

---

## 2. Invocation and exit code — live runs

The audit's §3 invocation was executed verbatim (only the scratch destination moved outside `/tmp`):

```bash
python3 scripts/check_relative_links.py --root . --strict \
  --json /home/node/tmp/opencode/c1-facts-s26.json > /home/node/tmp/opencode/c1-facts-s26.out 2>&1
echo "exit=$?"
```

| Run | UTC | Interpreter / flags | Scanned files | Links | OK | WARN | FAIL | Exit |
|---|---|---|---:|---:|---:|---:|---:|---:|
| A (audit's exact command) | 13:37:25Z | `python3` `--root . --strict --json` | 2,672 | 890 | 531 | 0 | 359 | **2** |
| B (no flags) | 13:38:20Z | `python3` | 2,677 | 890 | 531 | 0 | 359 | **2** |
| C (absolute root) | 13:38:22Z | `python3 --root /home/node/work/memdio --strict` | 2,677 | 890 | 531 | 0 | 359 | **2** |
| D (project venv) | ~13:41Z | `.venv/bin/python --root . --strict` | 2,681 | 890 | 531 | 0 | 359 | **2** |

Header of every run (verbatim): `Scanned <n> Markdown files, 890 relative link(s).` /
`OK=531  WARN=0  FAIL=359`. Output body is **362 lines** = 2 header lines + `BROKEN:` + 359 finding
lines, i.e. one line per FAIL, exactly as the audit's §3 implies.
Exit **2** in all four runs; it is produced by the 359 broken links, not by warnings (`WARN=0`), so the
audit's parenthetical "`--strict` makes WARN fail too" is a correct statement of the contract but not
the cause of this exit code.

---

## 3. Baseline counts — audit's evidence vs live

The audit's scratch artifacts still exist, outside the repo:

| Artifact | Size | mtime (UTC) | Counters |
|---|---:|---|---|
| `/tmp/opencode/c1-link-audit-s26.json` | 88,215 B | 12:52:03Z | `scanned_files=2470`, `total_targets=890`, `ok=531`, `warn=0`, `fail=359`; `broken` = 359 rows; `warnings` = 0; `root=/home/node/work/memdio` |
| `/tmp/opencode/c1-link-audit-s26.out` | 106,238 B | 12:52:03Z | 362 lines; header `Scanned 2470 Markdown files, 890 relative link(s).` / `OK=531  WARN=0  FAIL=359` |

My independent run A produced the same counters in a JSON of the **same byte size** (88,215 B):

```
scanned_files=2672  total_targets=890  ok=531  warn=0  fail=359   (exit 2)
json sha256 380bf10e98904ff9f29250027ff5fc8d46a42f41548f1c3d221a6744ca6bd4e7
```

Arithmetic checks:

- `OK + WARN + FAIL = 531 + 0 + 359 = 890 = total_targets` ✓ (header and JSON agree).
- **Live vs snapshot split** (module import, `crl.check_root(Path('.').resolve())`, all 890 findings):
  live tree **236** findings = **135 OK + 101 FAIL**; `source-snapshot*` paths **654** findings =
  **396 OK + 258 FAIL**. The audit's "101 live FAIL + 258 snapshot FAIL" is exact.
- **Findings under `docs/`: 0** (all statuses) — the audit's claim holds.
- **Inbound hits: 0** across all 890 findings for targets naming `IMPLEMENTATION_PLAN.md`,
  `MVP_PLAN.md`, `memdio-complete-plan.md`, `progress-checklist.md`, `docs/history` or
  `legacy-plans` — the audit's headline inbound-link claim holds under its all-status method.
- The four move sources yield **0 checker findings** (their `](#…)` self-anchors are skipped by the
  checker's `#` filter). Raw extraction still counts **10 self-anchors, 0 relative targets** in
  `docs/history/memdio-complete-plan.md`, matching the audit.

---

## 4. Drift of the "scanned files" figure (the audit's own caveat)

Recorded captures of the same link set, in time order:

| UTC | Scanned files | Links / OK / WARN / FAIL | Source |
|---|---:|---|---|
| 12:52:03Z | 2,470 | 890 / 531 / 0 / 359 | audit's own JSON and `.out` |
| 13:07Z | 2,535 | 890 / 531 / 0 / 359 | `plans/work-p6-c1-link-audit-verify-s26.md:36–38` |
| 13:33:54Z | 2,653 | 890 / 531 / 0 / 359 | `plans/work-p6-c1-baseline-counts-s26.md` |
| ~13:3xZ | 2,660 | 890 / 531 / 0 / 359 | `plans/phase6-c2-q5-execution-plan-draft-fix3-s26.md:248–249` |
| 13:37:25Z | 2,672 | 890 / 531 / 0 / 359 | this report, run A |
| 13:38:20Z | 2,677 | 890 / 531 / 0 / 359 | this report, run B/C |
| ~13:41Z | 2,681 | 890 / 531 / 0 / 359 | this report, run D |

The audit's drift observation ("scanned-file count drifts upward with concurrent plan writes while the
link totals stay byte-for-byte flat") is confirmed over a 211-file spread: **+211 files added, zero
change in links/OK/WARN/FAIL**. Its 2,470 figure is a faithful point-in-time value, not a bound.

---

## 5. Adjacent claims spot-checked (not the task's core, all reproduced)

- `docs/history/` contains exactly the four expected leaf files; `docs/history/legacy-plans/` absent;
  `docs/README.md` absent; `git status --porcelain -- docs/` empty;
  `git diff --cached --name-status -M -- docs/` empty; `docs/releases/phase0/` present with 9 entries.
- Prose-only old-path mentions at `plans/phase-plan.md:27`, `plans/phase-plan.md:32` and
  `status.md:137` are backticked inline code (blanked by the checker's code stripping), consistent
  with zero inbound findings.

---

## 6. Exact defects to correct in the audit (wording only)

1. `plans/work-p6-c1-link-audit-s26.md` §3, table header column "vs s23/s24/s25 baseline": replace with
   "vs the s24-live3/s25 baseline (890/531/0/359)"; the s23 frozen baseline is 218/132/86
   (`plans/phase6-link-baseline-s23.md:12`) and the s24 recheck is 436/264/172
   (`plans/work-p6-link-baseline-recheck-s24.md:18–19`), so "flat" is false for those two.
2. §3 closing paragraph: "the 258 snapshot failures are duplicate copies inside the preserved
   `source-snapshot-s24` and `source-snapshot-final-s24` trees" → 258 = 3 × 86, one copy being the
   nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/plans`
   (`plans/work-p6-link-check-live-s25.md:51–57`).

No count, exit code, invocation or C1 conclusion changes.

---

## 7. Read-only statement

Only `plans/work-p6-c1-checker-facts-s26.md` was written inside the repo. Checker scratch files were
written outside it: `/home/node/tmp/opencode/c1-facts-s26.{json,out}` (13:37:25Z, 88,215 B / 106,238 B),
`c1-facts-plain.out` (13:38:20Z), `c1-facts-abs.out` (13:38:22Z). No Git mutation, no test, no build,
no benchmark, no network. All figures are point-in-time on a worktree that other sessions are writing
to continuously.

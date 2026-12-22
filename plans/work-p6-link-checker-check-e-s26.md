# P6 link-checker audit — verification of `phase6-link-checker-audit-s23.md` (s26, part E)

**Task:** verify claims in `plans/phase6-link-checker-audit-s23.md` against live files.
**Mode:** READ-ONLY; only this report written. The checker was **run** (read-only; it writes only
with `--json`, and every artifact went to `/home/node/tmp`/`/tmp` outside the repo); no source
edit, no Git mutation, no benchmark, no network.
**Cutoff:** 2026-12-17 **15:19:27–15:21:50Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 0. Target and review position

`plans/phase6-link-checker-audit-s23.md` — **21,418 B, 377 lines, mtime 04:02:36Z**, tracked,
self-dated "~03:30Z · `phase5-parity` @ `64fae9b`" (an older HEAD; current tip is `e1b9066`).
Chain: this doc → CR (`review-phase6-link-checker-audit-s23` 03:41:59) →
`work-phase6-link-checker-audit-fix-s23` (03:52:13) → CR (03:59:36) →
`work-phase6-link-checker-audit-fix2-s23` (04:02:49) → **APPROVED (04:22:45)**. So the *fix2*
response is approved; the audited doc itself is the CR'd-but-corrected original.

## 1. Verified against the shipped script (exact)

| Claim | Live |
|---|---|
| `:15–16` "280 lines, pure stdlib (`argparse`, `re`, `pathlib`, `json`, `dataclasses`), introduced in `ad91c42`" | **280 lines** ✓, 9,593 B; imports = `__future__, argparse, json, re, sys, dataclasses, pathlib, typing` ✓ stdlib only; `git show -s ad91c42` → "feat(phase4): Mac repeat results, per-cell layout, parity tooling and phase plans" ✓ |
| `:18–19` "Docs in the header (L1-17) are accurate for the CLI surface" | `:1–17` = module docstring: stdlib-only, walks `*.md`, skips VCS/venv/build/task dirs, WARN-not-FAIL for `docs/history/legacy-plans/`, and the three exit codes ✓ matches the implementation below |
| `:42` `--root` → `Path(args.root).resolve()` "(main L249)"; must be a dir or `parser.error` | **`:249`** exact; `:252–253` `if not root.is_dir(): parser.error(...)` ✓; `rglob("*.md")` `:134` ✓ |
| `:44–47` exit semantics: 0 clean; 2 any FAIL or WARN-with-`--strict`; 3 usage error | live probes: default run **exit 2**; `--strict` **exit 2**; `--root /nonexistent-dir-xyz` **exit 3**; `--bogus-flag` **exit 3** ✓; `:274` `if result.broken or (args.strict and result.warnings)` ✓; `is_clean` `:81` ✓ |
| `:43` `--json` writes `{root, scanned_files, total_targets, ok, warn, fail, broken[], warnings[]}` | live `--json` output keys = exactly `broken, fail, ok, root, scanned_files, total_targets, warn, warnings` ✓; each finding = `{path, line, target, kind}` ✓ |
| `:63–80` symbol/line cites for accepted forms | `IMAGE_RE` **`:39`** ✓, `EXTERNAL_RE` **`:36`** ✓, `DEF_RE` **`:43`** ✓, `INLINE_CODE_RE` `:47` (used inside `strip_code` `:114–130`) ✓, `normalize` `:103`, `is_external` `:110`, `strip_code` **`:114`** ✓, `iter_markdown` **`:133`** ✓, `resolve` `:167`, `is_warn_dir` **`:173`** ✓, `resolved.exists()` **`:190`** ✓ — every single-number cite lands on or one line off the named definition |
| `:91–92` `SKIP_DIRS` L29 = `{.git,.venv,.venv_d2test,node_modules,target,.cao-tasks,dist}`; `SKIP_PREFIXES` L31 = `(".venv",)` | `:29` and `:31` verbatim ✓ |
| `:99–102` `WARN_DIR_SEGMENTS = ("docs","history","legacy-plans")` L33, matched exactly on first 3 parts; `docs/history/legacy-plans/` does not exist (4 files, no subdir) | `:33` ✓ + `:178` `tuple(rel.parts[:3])` ✓; `ls docs/history/` = exactly the 4 legacy docs, **no subdirectory** ✓ |
| `:95–98` bare `venv` absent from tree; `precheck:16`/`merge-map:154` ask C6 to add it | `ls -d venv` → absent ✓; `phase6-chunk-precheck.md:16` = "C6 … add bare `\"venv\"` to `SKIP_DIRS` L29 — currently only …" ✓ (the `merge-map:154` cite lands on a table-header row — the venv item is nearby, minor anchor drift) |
| `:103–105` the asymmetry that causes the failures: `.cao-tasks` skipped as **source** but not as **target** | live JSON inventory: **355 of 359** broken targets point into `.cao-tasks`, 4 other → mechanism exactly as described ✓ |
| `:158–159` "the checker is **not wired into CI**" | `.github/workflows/` contains no `check_relative_links` reference ✓ |

## 2. Baseline numbers — correct as of its capture, superseded live

`:24–30` recorded `Scanned 390 Markdown files, 218 relative link(s).` / `OK=132 WARN=0 FAIL=86` /
**exit 2**, and `:32–34` warns that the **file count drifts (306 → 322 → 333 → 390) while the
counters are what gates must key on**. Live at 15:20Z:
`Scanned 3223 Markdown files, 890 relative link(s).` / `OK=531 WARN=0 FAIL=359` / **exit 2**
(both default and `--strict`; `--json` agrees: `scanned_files=3223 total_targets=890 ok=531
warn=0 fail=359`). So the doc's *own* guidance is vindicated: its numbers are capture-scoped and
now stale — 86 → 359 FAIL, 218 → 890 links — while `WARN=0` still holds and exit is still 2. Its
advice ("gates must key on the counters") remains right; a reader who treated FAIL=86 as current
would be wrong by a factor of 4.

## 3. Classification (§4) — the one part that cannot be reproduced

`:113–114` splits the 86 into **85 targets under `.cao-tasks/20261205-phase0-resume/`** + **1
in-project typo** (`plans/phase3-linux-targets.md:320` → `phase3-wheel极matrix.md`, stray `极`) —
live: `.cao-tasks/20261205-phase0-resume/` is **absent** ✓ (so those 85 remain broken, and my live
run finds 355 `.cao-tasks`-targeted failures, consistent with the same class), and
`plans/phase3-linux-targets.md:320` still contains the `极` typo ✓. The 22-string rollup
(`:116–129`: 17× `e6-execution-runbook.md`, 10× `postfix-SOURCE_HASHES.txt`, 8× restart handoff, …)
can only be partially reproduced from today's 359 findings because the finding set has grown with
new plan authoring; the survivor claim (`:131–135`) that only `postfix-gate-a37-short.json` has a
tracked survivor at `docs/releases/phase0/` is **verified for the file's existence** ✓ (that path
exists) but the doc itself flags the identity check as still required.

`:146–152` / `:174–179` are a model of hedging: the 236-link/`OK=231 FAIL=5` (12-12) → 218/
`FAIL=86` delta is called a **hypothesis**, not a measurement, because no 12-12 inventory exists —
still true and, with FAIL now at 359, still the right epistemic posture. `:154–156`'s per-source
rollup (29/25/14/9/4/3/2) is inherited from `phase6-link-baseline-s23.md`, not re-derived.

## 4. Policy sections (§5–§6.1) — consistent with live state

`:165–173` the plan's §3 reference implementation prints `checked=N missing=M`; the shipped tool
prints `Scanned … OK/WARN/FAIL` and never prints `missing` ✓ — the same stale-`missing=0` defect
independently confirmed in the C1 and C2-Q2 checks (`execution-plan:136`,
`phase6-c2-rulings-brief.md:7`). `:187–189`/`:211–212` "absolute gate **blocked at FAIL=86**":
correct in kind, stale in number (**359**). `:191–196` the directory-wide `is_skip_target` skip is
recorded as **rejected/illustrative, no code** — live: no `is_skip_target` and no skip-target logic
exists in the script ✓. `:198–210` identity-scoped shape (named owner authorization, per-finding
`(path,line,kind,target)` list, `skipped[]` inventory, test matrix, gate still in force) — nothing
has been authorized or implemented since: `decisions.md` carries no link-gate exception entry ✓.

## 5. Bottom line

**The audit is technically exact: 280 lines / stdlib-only / `ad91c42`, the header contract, all
four exit codes (2/2/3/3 re-measured live), the `--json` schema, and 12 of 12 symbol line-number
cites land on the named definitions; the `.cao-tasks`-as-target asymmetry is confirmed by my own
inventory (355/359 findings) and the no-CI claim is true.** Its numbers are capture-scoped and now
superseded (390 files/218 links/`OK=132 FAIL=86` → **3,223/890/`OK=531 FAIL=359`**), which the doc
itself predicts and instructs readers to handle ("key on the counters"). The classification detail
(85 + 1, 22 distinct strings, the single tracked survivor) is only partially reproducible because
the task directory is gone and the finding set grew; the doc hedges causality as hypothesis, and
the typo cite (`phase3-linux-targets.md:320`) is still live. No skip/exception was authorized or
implemented, so its "gate blocked" verdict still stands — at FAIL=359.

## 6. Read-only compliance

Commands: `date`, `stat`, `wc`, `sed`, `awk`, `grep`, `ls`, `git show/log/ls-files/diff`, plus
four checker invocations (`--root .`, `--strict`, `--root /nonexistent-dir-xyz`, `--bogus-flag`,
`--json /tmp/opencode/lc26.json`) and one Python read of that JSON. Nothing written inside the
repo except this report; no Git mutation; no benchmark; no network.

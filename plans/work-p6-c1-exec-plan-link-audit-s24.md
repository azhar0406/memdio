# P6 C1 — execution-plan link audit (s24)

**Task:** read `plans/phase6-c1-execution-plan-draft-s24.md` and live README(s)
under `profiles/`; produce a read-only audit of every link that would break or
need rewrite for the planned C1 moves, with exact paths and counts.

**Mode:** READ-ONLY. No file was moved, created, edited, staged, committed, or
pushed; no tests, builds, or benchmarks. Only this audit file was written.

**Capture:** 2026-12-17T10:38:33Z · branch `phase5-parity` ·
HEAD `f206b1b3d2ab2d1708bc31e3d84b1caea11bf209` · Debian GNU/Linux 12, x86_64.
Counts are capture-time; Markdown files are still being added by concurrent
work.

**Planned moves audited (from `plans/phase6-c1-execution-plan-draft-s24.md` §1):**

| # | Old path | New path |
|---:|---|---|
| 1 | `docs/history/IMPLEMENTATION_PLAN.md` | `docs/history/legacy-plans/IMPLEMENTATION_PLAN.md` |
| 2 | `docs/history/MVP_PLAN.md` | `docs/history/legacy-plans/MVP_PLAN.md` |
| 3 | `docs/history/memdio-complete-plan.md` | `docs/history/legacy-plans/memdio-complete-plan.md` |
| 4 | `docs/history/progress-checklist.md` | `docs/history/legacy-plans/progress-checklist.md` |

Plus the planned new `docs/README.md` containing 6 links (4 to the new
destinations + 2 existing targets).

**Headline result:** **0 checked Markdown links break or need rewrite** for the
four moves (all-status scan: 0 of 890 relative targets name the four files or
`docs/history`). No live README has any relative Markdown link. `profiles/` does
not exist (no `profiles/README.md`); the nearest live README,
`profiling/README.md`, has 0 links. The only links that become valid due to the
plan are the 6 planned links in the new `docs/README.md`, whose 4 move-target
links require the moves to happen first.

---

## 0. `profiles/` live README check

- **`profiles/` is absent** from the repository (no directory, no file, no
  tracked path) at capture. `profiles/README.md` is absent. `~/.cao-profiles`
  is also absent on this host. The execution-plan draft contains no `profiles/`
  reference.
- The nearest live path is **`profiling/README.md`** (2,166 B, 52 lines), read
  live. It contains **0 Markdown links** (0 findings by
  `scripts/check_relative_links.py:scan_file`, 0 relative, 0 external). Its
  only path-like strings are in code blocks or inline code (`.venv/bin/python`
  at lines 11/15/18/52; `profiling/results/...` at lines 23–24; `.venv` at 45;
  `profiling/test_profile_memdio.py` at 52) and are not Markdown links.
- If the intended target was a future `profiles/README.md`, none exists to
  audit; nothing there can break from the C1 moves.

### 0.1 All live READMEs audited (8 files)

Every live `README.md` (excluding `.git`, `.venv`, `target`, `.pytest_cache`,
and `phase5-results/source-snapshot*`) was parsed with the real checker:

| README path | Size (B) | Checked findings | Relative links | External links |
|---|---:|---:|---:|---:|
| `README.md` | 13,663 | 1 | 0 | 1 (`https://github.com/xiaowu0162/LongMemEval`, line 129) |
| `bench-results/README.md` | 3,746 | 0 | 0 | 0 |
| `experiments/atto_benchmark/README.md` | 6,446 | 0 | 0 | 0 |
| `experiments/ced_audio_tagging/README.md` | 12,062 | 1 | 0 | 1 (`https://github.com/localai-org/ced.cpp`, line 21) |
| `integrations/README.md` | 2,651 | 0 | 0 | 0 |
| `memdio-rs/README.md` | 2,760 | 0 | 0 | 0 |
| `memorybench-provider/README.md` | 1,417 | 1 | 0 | 1 (`https://github.com/supermemoryai/memorybench`, line 3) |
| `profiling/README.md` | 2,166 | 0 | 0 | 0 |
| **Total (8)** | **44,911** | **3** | **0** | **3** |

**No live README has a relative Markdown link**, so no README link breaks or
requires rewriting for the planned moves. External links are skipped by the
checker and unaffected.

---

## 1. Checked Markdown links — full all-status scan

Method (read-only; uses the repo checker's own parser, which strips fenced code
blocks and inline code and scans links, images, and reference definitions with
OK/WARN/FAIL classification):

```bash
python3 - <<'PY'
import sys
from pathlib import Path
sys.path.insert(0, 'scripts')
import check_relative_links as c
r = c.check_root(Path('.').resolve())
needles = ('IMPLEMENTATION_PLAN', 'MVP_PLAN', 'memdio-complete-plan',
           'progress-checklist', 'docs/history')
hits = [f for f in r.findings
        if any(n in f.target for n in needles) or 'docs/history' in f.path]
print(r.scanned_files, r.total_targets, r.ok, r.warn, r.fail, 'hits=', len(hits))
for f in hits: print(f.path, f.line, f.kind, f.status, f.target)
PY
```

Capture result at 2026-12-17T10:38:33Z (HEAD
`f206b1b3d2ab2d1708bc31e3d84b1caea11bf209`):

```text
Scanned 2382 Markdown files, 890 relative link(s).
OK=531  WARN=0  FAIL=359
hits= 0
```

- **Links targeting one of the four old paths:** **0** (across OK, WARN and FAIL
  findings; a broken-only scan would not have been sufficient).
- **Links targeting any of the four new `legacy-plans` paths:** **0**.
- **Links targeting `docs/history` or anything under it:** **0**.
- **Links in files under `docs/history/`:** **0** relative findings.
- The global `FAIL=359` baseline is pre-existing and unrelated (101 live
  `plans/` + 258 snapshot-copy failures); `docs/` contributes 0 findings and the
  four moved files contribute 0.

**Conclusion for checked links:** **0 links break; 0 links need rewrite** for
the four moves. No inbound relative link points at any moved file or at
`docs/history`.

---

## 2. Links inside the four moved files (outbound)

Moving a Markdown file changes its base directory; outbound relative links would
need rewriting if present. Checked with the same parser:

| Moved source file | Lines | Checked findings | Relative targets | Anchor-only targets |
|---|---:|---:|---:|---:|
| `docs/history/IMPLEMENTATION_PLAN.md` | 67 | 0 | 0 | 0 |
| `docs/history/MVP_PLAN.md` | 77 | 0 | 0 | 0 |
| `docs/history/memdio-complete-plan.md` | 1,162 | 10 | 0 | 10 |
| `docs/history/progress-checklist.md` | 89 | 0 | 0 | 0 |
| **Total (4)** | **1,395** | **10** | **0** | **10** |

The 10 findings in `docs/history/memdio-complete-plan.md` are the self-anchor
table-of-contents links at lines 6–15:
`#1-executive-summary`, `#2-tech-stack`, `#3-system-architecture`,
`#4-technical-specifications`, `#5-implementation-phases`,
`#6-production-features`, `#7-testing--quality-assurance`,
`#8-deployment--operations`, `#9-performance--scalability`,
`#10-timeline--milestones`. These are fragment-only links within the same file;
they contain no relative path and continue to work after `git mv`. **0 outbound
links need rewrite.**

---

## 3. Raw link-like strings in code examples (not live links)

A raw regex over live Markdown found **24 link-like strings in 11 files** that
mention a moved filename or `docs/history`. All 24 are inside fenced code
blocks, inline code, or quoted examples, so the checker strips them and none is
a live link; none breaks from the moves and none requires a C1 rewrite. They are
recorded here for completeness:

| File | Line | Raw target (inside code/example) |
|---|---:|---|
| `plans/phase6-c1-execution-checklist-s24.md` | 103 | `docs/history/MVP_PLAN.md` |
| `plans/phase6-c1-execution-plan-draft-s24.md` | 196 | `history/legacy-plans/IMPLEMENTATION_PLAN.md` |
| `plans/phase6-c1-execution-plan-draft-s24.md` | 197 | `history/legacy-plans/MVP_PLAN.md` |
| `plans/phase6-c1-execution-plan-draft-s24.md` | 198 | `history/legacy-plans/memdio-complete-plan.md` |
| `plans/phase6-c1-execution-plan-draft-s24.md` | 199 | `history/legacy-plans/progress-checklist.md` |
| `plans/phase6-c6-execution-checklist-fix-s24.md` | 519 | `docs/history/legacy-plans/future.md` |
| `plans/phase6-c6-execution-checklist-s24.md` | 365 | `docs/history/legacy-plans/future.md` |
| `plans/phase6-link-baseline-s23.md` | 379 | `docs/history/legacy-plans/missing.md` |
| `plans/phase6-link-checker-audit-s23.md` | 284 | `docs/history/legacy-plans/future.md` |
| `plans/review-phase6-c1-prep-s23.md` | 8 | `docs/history/MVP_PLAN.md` |
| `plans/work-p6-c1-checker-path-audit-fix2-s24.md` | 57 | `history/legacy-plans/MVP_PLAN.md` |
| `plans/work-phase6-c1-readme-ref-inventory-fix-s24.md` | 310 | `history/legacy-plans/IMPLEMENTATION_PLAN.md` |
| `plans/work-phase6-c1-readme-ref-inventory-fix-s24.md` | 311 | `history/legacy-plans/MVP_PLAN.md` |
| `plans/work-phase6-c1-readme-ref-inventory-fix-s24.md` | 312 | `history/legacy-plans/memdio-complete-plan.md` |
| `plans/work-phase6-c1-readme-ref-inventory-fix-s24.md` | 313 | `history/legacy-plans/progress-checklist.md` |
| `plans/work-phase6-c1-readme-ref-inventory-fix2-s24.md` | 253 | `history/legacy-plans/IMPLEMENTATION_PLAN.md` |
| `plans/work-phase6-c1-readme-ref-inventory-fix2-s24.md` | 254 | `history/legacy-plans/MVP_PLAN.md` |
| `plans/work-phase6-c1-readme-ref-inventory-fix2-s24.md` | 255 | `history/legacy-plans/memdio-complete-plan.md` |
| `plans/work-phase6-c1-readme-ref-inventory-fix2-s24.md` | 256 | `history/legacy-plans/progress-checklist.md` |
| `plans/work-phase6-c1-readme-ref-inventory-s23.md` | 52 | `docs/history/MVP_PLAN.md` |
| `plans/work-phase6-c1-readme-ref-inventory-s23.md` | 89 | `history/legacy-plans/IMPLEMENTATION_PLAN.md` |
| `plans/work-phase6-c1-readme-ref-inventory-s23.md` | 90 | `history/legacy-plans/MVP_PLAN.md` |
| `plans/work-phase6-c1-readme-ref-inventory-s23.md` | 91 | `history/legacy-plans/memdio-complete-plan.md` |
| `plans/work-phase6-c1-readme-ref-inventory-s23.md` | 92 | `history/legacy-plans/progress-checklist.md` |

Per-file raw counts: `work-phase6-c1-readme-ref-inventory-s23.md` 5;
`phase6-c1-execution-plan-draft-s24.md` 4;
`work-phase6-c1-readme-ref-inventory-fix-s24.md` 4;
`work-phase6-c1-readme-ref-inventory-fix2-s24.md` 4; and 1 each in the other 7
files above = **24 in 11 files**. The four lines 196–199 in the execution-plan
draft are the proposed `docs/README.md` content inside a code fence; they become
live only when that README is created (see §4).

---

## 4. Links introduced by the planned new `docs/README.md`

`docs/README.md` is absent now. The draft's proposed content adds **6 relative
Markdown links** (source file would be `docs/README.md`):

| # | Link target as written | Resolves to | Currently exists? | Break/rewrite status |
|---:|---|---|---|---|
| 1 | `history/legacy-plans/IMPLEMENTATION_PLAN.md` | `docs/history/legacy-plans/IMPLEMENTATION_PLAN.md` | No (until move 1) | Resolves after move 1; requires moves before README creation |
| 2 | `history/legacy-plans/MVP_PLAN.md` | `docs/history/legacy-plans/MVP_PLAN.md` | No (until move 2) | Resolves after move 2; requires moves before README creation |
| 3 | `history/legacy-plans/memdio-complete-plan.md` | `docs/history/legacy-plans/memdio-complete-plan.md` | No (until move 3) | Resolves after move 3; requires moves before README creation |
| 4 | `history/legacy-plans/progress-checklist.md` | `docs/history/legacy-plans/progress-checklist.md` | No (until move 4) | Resolves after move 4; requires moves before README creation |
| 5 | `../plans/phase-plan.md` | `plans/phase-plan.md` | Yes | No rewrite needed |
| 6 | `../status.md` | `status.md` | Yes | No rewrite needed |

Checker note: a missing target under `docs/history/legacy-plans/` is classified
**WARN**, not FAIL, by `scripts/check_relative_links.py`
(`WARN_DIR_SEGMENTS = ("docs", "history", "legacy-plans")`); under `--strict`
that still yields exit 2. Creating the README before the moves would therefore
produce 4 WARNs. The execution plan's order (moves, then create README) avoids
that: post-move all 6 links are `ok`. Also, `docs/README.md` must not link
`AGENTS.md` or `GEMINI.md` (neither exists).

---

## 5. Plain-text path mentions (not links; may be stale text, not broken links)

These are not Markdown links and do not break under the checker, but are counted
for completeness because a move leaves old-path text stale. Capture-time counts at 2026-12-17T10:38:33Z over 993 live Markdown
files (excluding snapshot copies, caches, and this audit file):

| Pattern | Files | Lines | Links? |
|---|---:|---:|---|
| Old path text `docs/history/<one of the 4 names>` | 28 | 170 | No — 0 checker hits |
| New path text `[docs/history/]legacy-plans/<one of the 4 names>` | 12 | 111 | No — 0 checker hits |
| Any text containing `docs/history` | 119 | 568 | No — 0 checker hits |

Only **one non-`plans/` file** has old-path text: `status.md:137` (1 line;
backticked disambiguation prose; `status.md` is append-only and **not C1-edited**).
`plans/phase-plan.md:27,32` are the other current normative-doc mentions (2 lines;
backticked prose, **C4-owned**, not C1). All other old-path text is in planning/
evidence documents in `plans/`, most of which intentionally record the old source
paths or plan the move; they are historical text and must not be mass-rewritten
by C1. No non-`plans/` file mentions the new `legacy-plans` paths.

Full old-path textual-mention counts per file (28 files, 170 lines):

| Lines | File |
|---:|---|
| 27 | `plans/work-phase6-c1-readme-ref-inventory-fix-s24.md` |
| 17 | `plans/work-phase6-c1-readme-ref-inventory-fix2-s24.md` |
| 15 | `plans/phase4-claims-audit.md` |
| 14 | `plans/phase6-docs-merge-map.md` |
| 12 | `plans/phase6-c1-execution-plan-draft-s24.md` |
| 12 | `plans/work-p5-master-evidence-index-s24.md` |
| 11 | `plans/work-phase6-c1-readme-ref-inventory-s23.md` |
| 8 | `plans/phase6-readiness-s23.md` |
| 6 | `plans/phase4-claims-remediation.md` |
| 6 | `plans/phase6-execution-plan.md` |
| 6 | `plans/work-p6-c1-exec-plan-draft-verify-s24.md` |
| 4 | `plans/archive/CONSOLIDATION-SUMMARY.md` |
| 4 | `plans/phase6-c5-prep-s23.md` |
| 4 | `plans/phase6-docs-consolidation-plan.md` |
| 4 | `plans/work-p5-evidence-header-audit-fix-s24.md` |
| 3 | `plans/work-phase6-merge-map-fix4-s24.md` |
| 2 | `plans/phase-plan-r2.md` |
| 2 | `plans/phase-plan-r3.md` |
| 2 | `plans/phase-plan-r4.md` |
| 2 | `plans/phase-plan-r5.md` |
| 2 | `plans/phase-plan.md` |
| 1 | `plans/phase-plan-evidence-audit.md` |
| 1 | `plans/phase6-c1-execution-checklist-s24.md` |
| 1 | `plans/phase6-c5-execution-checklist-fix-s24.md` |
| 1 | `plans/review-phase-plan-evidence.md` |
| 1 | `plans/review-phase6-c1-prep-s23.md` |
| 1 | `plans/review-phase6-chunk-precheck-20261212.md` |
| 1 | `status.md` |
| **170** | **28 files** |

New-path textual mentions (12 files, 111 lines, all under `plans/`):
`work-phase6-c1-readme-ref-inventory-fix-s24.md` 32,
`work-phase6-c1-readme-ref-inventory-fix2-s24.md` 18,
`phase6-c1-execution-plan-draft-s24.md` 16,
`work-phase6-c1-readme-ref-inventory-s23.md` 13,
`work-phase6-merge-map-fix4-s24.md` 8,
`phase6-execution-plan.md` 6,
`archive/CONSOLIDATION-SUMMARY.md` 4,
`phase6-c5-prep-s23.md` 4,
`phase6-docs-merge-map.md` 4,
`phase6-readiness-s23.md` 4,
`phase6-c5-execution-checklist-fix-s24.md` 1,
`work-p6-c1-checker-path-audit-fix2-s24.md` 1.

---

## 6. Summary of exact counts (capture 2026-12-17T10:38:33Z)

| Category | Count | Breaks or needs rewrite for C1 moves? |
|---|---:|---|
| Checked links targeting the four old paths (OK/WARN/FAIL) | **0** | No |
| Checked links targeting the four new paths | **0** | No |
| Checked links targeting `docs/history` or beneath it | **0** | No |
| Live README relative links (8 READMEs) | **0** (3 external) | No |
| Live `profiles/` README | **absent** | No |
| Live `profiling/README.md` links | **0** | No |
| Outbound relative links inside the 4 moved files | **0** (10 anchor-only) | No |
| Raw link-like strings in code/examples | 24 in 11 files | No (not live links) |
| Planned new `docs/README.md` links | **6** (4 depend on moves, 2 exist) | Valid after moves; create README after moves |
| Old-path plain-text mentions | 170 lines / 28 files (1 line in `status.md`, 2 lines in `phase-plan.md`) | Not links; owners outside C1 for normative mentions |
| New-path plain-text mentions | 111 lines / 12 files (all `plans/`) | Not links |
| Global checker baseline | 890 targets, OK=531, WARN=0, FAIL=359, exit 2 (2,382 files scanned at capture; scanned-file count grows as concurrent files are added) | Pre-existing; unaffected by C1 |

**Bottom line:** the planned four `git mv`s break **zero** Markdown links and
require **zero** link rewrites. The new `docs/README.md` adds six links; all
six resolve once the moves precede README creation. Plain-text old-path mentions
are not checker links; do not mass-rewrite them, and leave `status.md`
append-only and `plans/phase-plan.md` to C4. No `profiles/` README exists; the
nearest live README (`profiling/README.md`) has no links.

---

## 7. Files

| Path | Status |
|---|---|
| `plans/work-p6-c1-exec-plan-link-audit-s24.md` | This audit (new; only write) |
| `plans/phase6-c1-execution-plan-draft-s24.md`, all 8 live READMEs including `profiling/README.md`, 4 `docs/history/*.md` sources, `scripts/check_relative_links.py`, all scanned Markdown | Read only |

Read-only; no source/doc/evidence/Git mutation; no tests; no benchmark.

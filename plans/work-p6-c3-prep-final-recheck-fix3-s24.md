# WORK (fix3) — P6 C3 prep final recheck (session 24)

**Task:** resolve all three required changes in
`plans/review-p6-c3-prep-final-recheck-fix2-s24.md` (CHANGES_REQUESTED) against
`plans/work-p6-c3-prep-final-recheck-fix2-s24.md` (and the earlier recheck/fix files it
supersedes), grounded in the APPROVED `plans/phase6-c3-prep-fix-s24.md` and the approved
baseline `plans/work-p6-c3-live-inventory-final-fix-s24.md`.

**Mode:** READ-ONLY. Only this file was written. No C3 operation, no `git mv`, no file move,
no source/test/evidence/plan/config edit, no Git-mutating command, no benchmark, no network or
credential action.

**Capture (UTC):** **2026-12-17T09:55:21Z** · **Branch:** `phase5-parity` · **HEAD:**
`6a8e587f759dbf41b34e9ce49f57ba01060e8026`.
**Host:** Debian GNU/Linux 12, x86_64.

**Concurrent-write limit:** this tree is shared and drifting. Between two read-only runs
49 seconds apart the top-level Markdown count moved from 752 (09:54:32Z) to 756 (09:55:21Z),
and HEAD moved during the task (`2205f8c` at 09:51:51Z → `6a8e587` by 09:54Z). Every count
below is a one-point-in-time snapshot at 09:55:21Z; re-run the script in §3 immediately
before any decision. No claim of "total reproducibility" is made: the script reproduces the
snapshot only while the tree, index and HEAD remain as at capture.

---

## 0. Review required changes and resolution

| Review required change | Resolution in this fix |
|---|---|
| **RC1 — Provide the actual comparable reproduction.** Replace the placeholder script; include literal 12-file `LIVE_SET`, tracked/untracked/ignored enumeration, exact core-normalization/pairing rules and collision checks; include approved baseline and like-for-like old-filter as well as live-exclusion census with tracked/untracked/orphan/collision figures in both scopes; compare saved path sets or clearly label net-drift-only; reclassify current per-file inventory; stamp capture UTC/HEAD/concurrent-write limits. | **§1–§4.** §3 is a complete self-contained script (no placeholder/ellipsis) with literal `LIVE_SET`, `git ls-files` tracked/untracked/ignored enumeration, exact `review-<stem>.md` ↔ `work-<stem>.md` pairing, collision checks, both scopes and baseline constants. §2 reports both scopes with tracked/untracked/ignored, paired/orphan and collision figures, the approved baseline and a clearly labelled net-drift-only comparison (no saved baseline path sets exist; current path-set SHA-256 values are recorded for future exact comparison). §2.3 states the current per-file inventory is **not** reclassified/approved; every path still needs individual disposition. |
| **RC2 — Use regular-file and directory definitions consistently.** `plans/*.md` / "any item matching `*.md`" is not a regular-file test; enumerate entries, hidden entries, regular files, directories and Markdown regular files explicitly and use the same predicates in every scope and the executable reproduction. | **§1.** Explicit `os.scandir`/lstat definitions: entries, hidden entries, regular files, directories, symlinks/other, Markdown **regular** files, Markdown directories. No shell `plans/*.md` glob is used. The script in §3 applies the same predicates to all three scopes. At capture: 758 entries = 757 regular files + 1 directory (`archive`), 0 symlinks, 0 other; 756 Markdown regular files; 0 Markdown directories. |
| **RC3 — Remove the execution-approval implication and restore all retained protections.** Remove "safe-move candidates" and "approved move sequence"; state this task performed no C3 operation, all unsafe original execution recommendations remain superseded, D-003/content-edit holds still apply; retain strict zero-FAIL/WARN post-move gate and the independent occurrence-aware baseline/diff; retain the two control-file prerequisites. | **§5.** Both phrases are explicitly withdrawn as erroneous; no C3 operation occurred; no move authority exists; all unsafe original recommendations remain superseded. §5 restates D-003 and content-edit/per-file/control holds, the two reviewed-replacement and approved-reference-update prerequisites, the strict zero-new-failure and absolute `FAIL=0 WARN=0` gate, and the independent occurrence-aware `--strict --json` baseline plus full per-link inventory/diff. |

---

## 1. Definitions and top-level enumeration

All predicates below are applied with Python `os.scandir`/`lstat` semantics (symlinks never
followed) and the same predicates are used in the §3 script. Shell globs such as `plans/*.md`
are **not** used because they can match a directory whose name ends in `.md`.

| Term | Predicate used here |
|---|---|
| Top-level entry | Immediate child of `plans/` (regular file, directory, symlink or other). |
| Hidden entry | Entry whose name starts with `.`; included in total entries, separately listed. |
| Regular file | `DirEntry.is_file(follow_symlinks=False)` / `stat.S_ISREG`. |
| Directory | `DirEntry.is_dir(follow_symlinks=False)` / `stat.S_ISDIR`. |
| Symlink / other | `is_symlink()` or neither regular file nor directory; counted separately. |
| Markdown regular file | Regular file whose name ends with `.md` (case-sensitive). |
| Markdown directory | Directory whose name ends with `.md`; excluded from every Markdown scope. |
| Tracked | Top-level `plans/<name>` present in the git index (`git ls-files -z -- plans`); this means indexed, not necessarily clean. |
| Untracked | Top-level path returned by `git ls-files --others --exclude-standard -z -- plans`. |
| Ignored | Top-level path returned by `git ls-files --others --ignored --exclude-standard -z -- plans`. |
| Unexplained | Top-level path in neither tracked, untracked nor ignored set (0 at capture). |
| Archive entry | Any immediate child of `plans/archive/`; collisions compare scope basenames against archive entry names. |
| Live-exclusion scope | Markdown regular files **not** in the literal 12-file `LIVE_SET`. |
| Old-filter scope | Markdown regular files **not** matched by the 5 exact names plus 2 patterns (`stale-claims-*.md`, `readme-link-check-*.md`) of the legacy filter. |
| Pairing core | For a file `review-<stem>.md`, its expected partner is `work-<stem>.md`; for `work-<stem>.md`, `review-<stem>.md`. `<stem>` is the exact byte string between prefix and `.md`; case-sensitive, no trimming, lowercasing, fuzzy matching or suffix normalization. Pairing is evaluated only within the same scope. |

### 1.1 Captured top-level dimensions (2026-12-17T09:55:21Z, HEAD `6a8e587`)

| Measure | Value | Basis |
|---|---:|---|
| Top-level entries | **758** | 757 regular files + 1 directory (`archive`) + 0 symlinks + 0 other |
| Hidden entries | **1** | `.tmp-d10-plans-state.json` (regular file, tracked, non-Markdown) |
| Hidden regular files | **1** | `.tmp-d10-plans-state.json` |
| Regular files | **757** | `is_file(follow_symlinks=False)` |
| Directories | **1** | `archive` |
| Symlinks / other | **0 / 0** | lstat test |
| Markdown regular files | **756** | regular file, name ends `.md` |
| Markdown directories | **0** | none present; shell glob would count any if present |
| Non-Markdown regular files | **1** | `.tmp-d10-plans-state.json` |
| Tracked / untracked / ignored — all top-level regular files | **742 / 15 / 0** | `git ls-files` enumeration |
| `plans/archive/` entries | **1** | `CONSOLIDATION-SUMMARY.md` |

---

## 2. Census results: both scopes, baseline, drift and per-file status

### 2.1 Current scopes (2026-12-17T09:55:21Z, HEAD `6a8e587`)

| Measure | All top-level Markdown regular files | Live-exclusion scope (`md − 12 LIVE_SET`) | Old-filter scope (`md − old filter`) |
|---|---:|---:|---:|
| Total | **756** | **744** | **748** |
| Tracked | 741 | 729 | 733 |
| Untracked | 15 | 15 | 15 |
| Ignored | 0 | 0 | 0 |
| Unexplained | 0 | 0 | 0 |
| `review-*.md` (total; tracked/untracked/ignored) | 318; 315/3/0 | 318; 315/3/0 | 318; 315/3/0 |
| `work-*.md` (total; tracked/untracked/ignored) | 290; 278/12/0 | 290; 278/12/0 | 290; 278/12/0 |
| Exact-name paired reviews (= paired works) | 132 | 132 | 132 |
| Orphan reviews | 186 | 186 | 186 |
| Orphan works | 158 | 158 | 158 |
| Archive collisions | 0 | 0 | 0 |
| Sorted path-set SHA-256 (current, `\n`-terminated) | `99a8f9377f21058792e06bd3b4f258a54bcabb089629b079671d922856322623` | `e514d6e19479cfaabc0e319834e0096636b419cd2eb13a64aa67fa16dac481a1` | `380fe89da7830e7bf0122368664957444e2c9472b794c88d079b476df2e290fb` |

Identity checks: reviews reconcile in every scope (`132 + 186 = 318`); works reconcile
(`132 + 158 = 290`). All 12 `LIVE_SET` files are present as Markdown regular files
(`live_set_missing []`). Ignored and unexplained are 0, so every top-level regular file is
accounted for by tracked or untracked.

**Scope membership is a census only, not approval.** No file is an approved archive
candidate. The sets are named "scope" rather than "candidates" to avoid implying move
approval.

**Literal 12-file `LIVE_SET`:** `phase-plan.md`, `phase-plan-r5.md`,
`phase6-execution-plan.md`, `phase6-docs-consolidation-plan.md`, `phase6-ops-docs.md`,
`phase6-dryrun-path-audit.md`, `phase6-readiness-s23.md`, `phase6-c2-rulings-brief.md`,
`phase6-c3-prep-s23.md`, `stale-claims-inventory.md`, `stale-claims-recheck.md`,
`readme-link-check-20261212.md`.

**Old-filter exclusion predicate:** 5 exact names (`phase-plan.md`, `phase-plan-r5.md`,
`phase6-execution-plan.md`, `phase6-docs-consolidation-plan.md`, `phase6-ops-docs.md`) plus 2
case-sensitive patterns (`stale-claims-*.md`, `readme-link-check-*.md`). At capture 8 files
were excluded: `phase-plan-r5.md`, `phase-plan.md`, `phase6-docs-consolidation-plan.md`,
`phase6-execution-plan.md`, `phase6-ops-docs.md`, `readme-link-check-20261212.md`,
`stale-claims-inventory.md`, `stale-claims-recheck.md`. The old-filter scope is wider than
the live-exclusion scope only by 4 files: `phase6-c2-rulings-brief.md`,
`phase6-c3-prep-s23.md`, `phase6-dryrun-path-audit.md`, `phase6-readiness-s23.md`
(`live_scope_only_vs_old []`). The old filter is not authority for classification or moves.

### 2.2 Approved baseline (2026-12-17T08:17:40Z, HEAD `64fae9b`) and net drift

Baseline source: `plans/work-p6-c3-live-inventory-final-fix-s24.md` §1/§4 (the census the
review of that file verified). Baseline recorded **counts and a few samples only; it saved
no full path set**, so exact path-set comparison is not possible. The comparison below is
therefore explicitly **net-drift-only**, not a per-file disposition proof.

| Measure | Approved baseline (recorded 08:17:40Z) | Current (09:55:21Z) | Net drift only |
|---|---:|---:|---:|
| Top-level entries | 521 (520 files + 1 dir) | 758 (757 files + 1 dir) | +237 |
| Top-level regular files | 520 (519 md + 1 non-md) | 757 (756 md + 1 non-md) | +237 |
| Markdown regular files | 519 | 756 | +237 |
| All Markdown tracked / untracked | 189 / 330 | 741 / 15 | tracked +552; untracked −315 |
| Live-exclusion scope total (baseline row: "old-filter regeneration list", 12-file live set excluded) | 507 (181 tracked / 326 untracked) | 744 (729 tracked / 15 untracked) | +237 |
| Old-filter scope total (baseline not separately recorded; derived from 519 − 8 old-filter exclusions) | 511 (181 tracked / 330 untracked) | 748 (733 tracked / 15 untracked) | +237 |
| `review-*.md` / `work-*.md` | 224 (99 tracked / 125 untracked) / 156 (0 tracked / 156 untracked) | 318 (315/3/0) / 290 (278/12/0) | +94 / +134 |
| Exact-name paired reviews | 69 | 132 | +63 |
| Orphan reviews / orphan works | 155 / 87 | 186 / 158 | +31 / +71 |
| Archive entries / collisions | 1 / 0 | 1 / 0 | 0 / 0 |

Baseline notes: (a) the baseline's candidate row is labelled "old-filter regeneration list"
but its script's `is_candidate` excludes the 12-file `LIVE_SET`, so that recorded 507 is used
here as the live-exclusion baseline; (b) the baseline recorded `0` collisions for the
old-filter list and for all Markdown; (c) the baseline's pairing counts were overall counts,
and because none of the old-filter exclusions is a `review-*` or `work-*` file they are the
same within both scopes; (d) the baseline recorded 62 reviews mentioning work paths, 42
mentioning their exact partner and 1 dangling content reference; content-reference counts are
not part of core pairing and are not compared here; (e) the old-filter baseline 511 is
arithmetic derived from the recorded 519 total, 189/330 tracked/untracked split and the fixed
8-file old-filter exclusion set (all tracked non-review/work files), not an independently
saved baseline path set.

### 2.3 Current per-file inventory status (reclassification not performed)

No current per-file inventory has been individually reclassified or approved. All 756 current
top-level Markdown regular files (744 in the live-exclusion scope; 748 in the old-filter
scope) require per-file disposition (`KEEP LIVE`, `ARCHIVE CANDIDATE`, `DEFER/USER-GATED`)
with owner, rationale and explicit signature before any later execution. **0 archive
candidates are approved.** The current path-set SHA-256 values in §2.1 are recorded so a
future reviewer can compare exact path sets; no baseline path set exists to compare against.
The historical 203-row snapshot, the 9-file link-audit list and the old-filter scope are not
approval lists.

---

## 3. Complete self-contained reproduction script

Copy the block below to a local file and run `python3 <file>` from
`/home/node/work/memdio`. It writes nothing and prints the same measures (with the current
capture UTC/HEAD) while the tree remains at the captured state. There is no placeholder or
ellipsis in this script.

```python
#!/usr/bin/env python3
# Read-only P6-C3 census. Run from /home/node/work/memdio.
# Writes nothing; prints one point-in-time snapshot. Counts drift with concurrent writers.
import datetime, fnmatch, hashlib, os, subprocess
from pathlib import Path

root = Path('/home/node/work/memdio')
plans = root / 'plans'
archive = plans / 'archive'

def git(*args):
    return subprocess.check_output(['git', '-C', str(root), *args])

print('captured_at_utc', datetime.datetime.now(datetime.timezone.utc)
      .strftime('%Y-%m-%dT%H:%M:%SZ'))
print('head', git('rev-parse', 'HEAD').decode().strip())
print('branch', git('branch', '--show-current').decode().strip())

# lstat-based top-level enumeration: never follow symlinks; never use shell globs.
entries = sorted(os.scandir(plans), key=lambda e: e.name)
names = [e.name for e in entries]
dirs = sorted(e.name for e in entries if e.is_dir(follow_symlinks=False))
regfiles = sorted(e.name for e in entries if e.is_file(follow_symlinks=False))
symlinks = sorted(e.name for e in entries if e.is_symlink())
other = sorted(e.name for e in entries if not (e.is_file(follow_symlinks=False)
              or e.is_dir(follow_symlinks=False) or e.is_symlink()))
hidden_entries = sorted(n for n in names if n.startswith('.'))
hidden_regfiles = sorted(n for n in regfiles if n.startswith('.'))
md = sorted(n for n in regfiles if n.endswith('.md'))
md_dirs = sorted(n for n in dirs if n.endswith('.md'))
nonmd = sorted(n for n in regfiles if not n.endswith('.md'))

def git_top(args):
    """Return top-level plans/<name> paths only (no slash in remainder)."""
    out = set()
    for b in git(*args).split(b'\0'):
        if not b:
            continue
        p = b.decode('utf-8', 'surrogateescape')
        if p.startswith('plans/'):
            rest = p[len('plans/'):]
            if rest and '/' not in rest:
                out.add(rest)
    return out

tracked = git_top(['ls-files', '-z', '--', 'plans'])
untracked = git_top(['ls-files', '--others', '--exclude-standard', '-z', '--', 'plans'])
ignored = git_top(['ls-files', '--others', '--ignored', '--exclude-standard', '-z', '--', 'plans'])
md_set = set(md)

def classify(lst):
    s = set(lst)
    return (sorted(s & tracked), sorted(s & untracked), sorted(s & ignored),
            sorted(s - (tracked | untracked | ignored)))

# Literal 12-file LIVE_SET (candidate exclusions), exact basenames.
LIVE_SET = {
    'phase-plan.md', 'phase-plan-r5.md', 'phase6-execution-plan.md',
    'phase6-docs-consolidation-plan.md', 'phase6-ops-docs.md',
    'phase6-dryrun-path-audit.md', 'phase6-readiness-s23.md',
    'phase6-c2-rulings-brief.md', 'phase6-c3-prep-s23.md',
    'stale-claims-inventory.md', 'stale-claims-recheck.md',
    'readme-link-check-20261212.md',
}
# Old-filter exclusion predicate (5 exact names + 2 case-sensitive glob patterns).
OLD_EXACT = {
    'phase-plan.md', 'phase-plan-r5.md', 'phase6-execution-plan.md',
    'phase6-docs-consolidation-plan.md', 'phase6-ops-docs.md',
}
OLD_PATTERNS = ('stale-claims-*.md', 'readme-link-check-*.md')
def old_excluded(f):
    return f in OLD_EXACT or any(fnmatch.fnmatchcase(f, p) for p in OLD_PATTERNS)

archive_entries = sorted(e.name for e in os.scandir(archive))
archive_files = sorted(e.name for e in os.scandir(archive) if e.is_file(follow_symlinks=False))

def sha_set(lst):
    return hashlib.sha256(('\n'.join(lst) + '\n').encode('utf-8')).hexdigest()

def scope_stats(label, lst):
    s = set(lst)
    tr, un, ig, unexp = classify(lst)
    reviews = sorted(f for f in s if f.startswith('review-') and f.endswith('.md'))
    works = sorted(f for f in s if f.startswith('work-') and f.endswith('.md'))
    # Exact core pairing: review-<stem>.md <-> work-<stem>.md, byte-exact and
    # case-sensitive; no trimming/lowercasing/fuzzy suffix normalization.
    paired_reviews = [f for f in reviews
                      if ('work-' + f[len('review-'):]) in s]
    orphan_reviews = [f for f in reviews if f not in set(paired_reviews)]
    paired_works = [f for f in works
                    if ('review-' + f[len('work-'):]) in s]
    orphan_works = [f for f in works if f not in set(paired_works)]
    collisions = sorted(s & set(archive_entries))
    r_tr, r_un, r_ig, _ = classify(reviews)
    w_tr, w_un, w_ig, _ = classify(works)
    print(f'--- {label} ---')
    print('total', len(lst), 'tracked', len(tr), 'untracked', len(un),
          'ignored', len(ig), 'unexplained', len(unexp))
    print('reviews', len(reviews), 'reviews_tracked_untracked_ignored',
          len(r_tr), len(r_un), len(r_ig))
    print('works', len(works), 'works_tracked_untracked_ignored',
          len(w_tr), len(w_un), len(w_ig))
    print('paired', len(paired_reviews), 'orphan_reviews', len(orphan_reviews),
          'orphan_works', len(orphan_works))
    print('collisions', len(collisions), collisions)
    print('sha256_sorted_paths', sha_set(lst))

print('top_entries', len(names))
print('regular_files', len(regfiles), 'directories', len(dirs),
      'symlinks', len(symlinks), 'other', len(other))
print('hidden_entries', hidden_entries)
print('hidden_regular_files', hidden_regfiles)
print('directories', dirs)
print('markdown_regular_files', len(md), 'markdown_directories', md_dirs)
print('nonmd_regular_files', nonmd)
print('tracked_top_all', len(tracked), 'untracked_top_all', len(untracked),
      'ignored_top_all', len(ignored))
print('archive_entries', archive_entries)

scope_stats('all_top_level_markdown_regular_files', md)
print('live_set_present_in_md', len(LIVE_SET & md_set),
      'live_set_missing', sorted(LIVE_SET - md_set))
live_scope = sorted(f for f in md if f not in LIVE_SET)
scope_stats('live_exclusion_scope', live_scope)
print('old_filter_excluded_present', sorted(f for f in md if old_excluded(f)))
old_scope = sorted(f for f in md if not old_excluded(f))
scope_stats('old_filter_scope', old_scope)
print('live_scope_only_vs_old', sorted(set(live_scope) - set(old_scope)))
print('old_scope_only_vs_live', sorted(set(old_scope) - set(live_scope)))

# Recorded approved baseline (work-p6-c3-live-inventory-final-fix-s24.md,
# 2026-12-17T08:17:40Z, HEAD 64fae9b): counts for net-drift print only.
BASELINE = {
    'top_entries': 521, 'regular_files': 520, 'markdown_regular_files': 519,
    'all_md_tracked': 189, 'all_md_untracked': 330,
    'live_scope_total': 507, 'live_scope_tracked': 181, 'live_scope_untracked': 326,
    'reviews': 224, 'works': 156, 'paired': 69,
    'orphan_reviews': 155, 'orphan_works': 87, 'collisions': 0,
}
print('baseline_recorded', BASELINE)
print('net_drift_only_no_saved_baseline_path_sets',
      'md', len(md) - BASELINE['markdown_regular_files'],
      'entries', len(names) - BASELINE['top_entries'],
      'live_scope', len(live_scope) - BASELINE['live_scope_total'])
```

The script was run read-only at 09:55:21Z; the values it printed are the §1.1 and §2.1
tables above. Re-running later must be expected to print different counts (for example the
concurrent 09:54:32Z run printed 752 Markdown files, not 756).

---

## 4. Retained scope facts (unchanged, re-checked)

- Approved governing prep: `plans/phase6-c3-prep-fix-s24.md` (APPROVED by
  `plans/review-phase6-c3-prep-fix-s24.md`); its S23 203-row table is historical (captured
  2026-12-16), not an execution list. No filename convention generates an approved list.
- Nine files named in the old recheck's §3.1 are historical link-audit observations, not an
  approved move list; each needs individual disposition and sign-off.
  `release-cut-workflow.md` is also a C7 sibling input and is not assumed archival.
- Control files stay live at their present paths unless a reviewed replacement exists and a
  reviewed reference-update plan is approved first: `phase6-docs-merge-map.md`,
  `phase6-chunk-precheck.md`, `phase6-user-gated-items.md`, `phase6-c2-rulings-brief.md`,
  and the current Phase 6 execution/ops/dry-run/readiness/C3–C6 preparation records. The two
  prerequisites are retained: (1) reviewed replacement authored; (2) formal approved
  reference-update plan executed before any control is reclassified.
- `plans/README.md` is absent (ownership overlap C1/C3 unresolved); `plans/archive/
  CONSOLIDATION-SUMMARY.md` is tracked; `plans/phase6-docs-consolidation-plan.md:300`
  `./phase-plan-r4.md` resolves today, so it must not be labelled broken; `plans/phase-plan.md`
  is C4-owned; `plans/memdio-issues.md` is absent while root `memdio-issues.md` exists.
- The 57 resolving `../` links across nine files are historical and require revalidation;
  any link rewrite or typo fix is a content edit outside leaf-move-only C3 scope, needing
  separate scope/ownership approval. Do not perform or assume those fixes.

---

## 5. Execution authority removed; retained protections restored

### 5.1 Withdrawal of execution-approval wording

The fix2 §4 sentences calling files "safe-move candidates" and referring to an "approved move
sequence" were erroneous and are **withdrawn**. No move list, candidate set or sequence is
approved. **This task performed no C3 operation**: no `git mv`, no move, no deletion, no
rename, no edit to any checked document. All unsafe original recheck recommendations (including
"should be moved", critical-drift labels, direct instructions to move the nine files, and the
optionalized gate) remain **superseded** by `plans/work-p6-c3-prep-final-recheck-fix-s24.md`
and this fix3. The 0 approved archive candidates and every held path remain held.

### 5.2 Holds and dispositions

- **D-003 working-mode hold still applies** (`decisions.md` D-003): while E is held, workers
  plan and review only — no source-code changes, no remote access, no benchmarks, no commits
  from this task; each plan task writes exactly one new file under `plans/`.
- Every current top-level Markdown regular path (756) requires individual `KEEP LIVE`,
  `ARCHIVE CANDIDATE` or `DEFER/USER-GATED` disposition with owner, rationale and reviewer
  sign-off. Any file without individual classification or sign-off is **HOLD / NOT APPROVED**.
- Per-file sign-off, control-file protection and the two prerequisites in §4 remain in force.
- Content edits (link rewrites, inbound-reference edits, typo fix) are outside C3 leaf-move
  scope and need separate documented approval and ownership; no silent edits.
- C3 remains **NOT READY / BLOCKED** pending a reviewed, per-file dispositioned list, a signed
  durable candidate artifact (identity/hash or immutable revision), and a fresh collision
  recheck against exactly that list. A collision at execution time means **stop**; filenames
  must not be changed to resolve it.
- Do not assert session-wide no-deletions or other owners' inactivity; this recheck reports
  only what the read-only census observed at 09:55:21Z.

### 5.3 Required future reference-integrity gate and occurrence-aware baseline/diff

- **Independent pre-move baseline:** immediately before any later approved move, run the
  actual repository checker with same root and record stdout, exit code and JSON at a unique
  per-run durable path outside the moved tree:
  `python3 scripts/check_relative_links.py --root . --strict --json <unique-run>/before.json`.
  A fresh baseline is required; the prep's observed checker count and the S23 `FAIL=86` are
  historical and substitute for nothing.
- **Occurrence-aware full per-link inventory/diff:** preserve before/after inventories from
  the checker's `check_root`/`Finding` results for every scanned relative link, image and
  reference definition, recording source path, line, kind, raw normalized target, resolved
  path and status (`ok`, `warn`, `fail`). Map only approved moved-source paths
  `plans/<name>` → `plans/archive/<name>` and compare using the identity **(post-mapping
  source path, occurrence/kind, target)** so every before record has an after classification
  or explicit disposition. Pair with targeted inbound-reference verification for moved files;
  use the repository checker semantics, not a custom regex as a complete audit. Aggregate
  totals alone are not accepted.
- **Strict post-move gate:** repeat the strict checker and full per-link inventory using the
  same repository root, tool version and normalization. Publish actual exit code, totals, and
  per-link introduced / repaired / unchanged lists; require **zero newly introduced failures**
  and no unexplained changed resolutions. Separately retain the absolute strict gate as
  **blocked until `FAIL=0` and `WARN=0`** are reached, or the governing acceptance criteria
  explicitly say otherwise. Verify the exact executed move log against the signed artifact and
  that archived paths exist; C5 may finalize only after that reconciliation. **No execution has
  happened, so nothing is "verified": this is a required future gate, and "not executed" is
  not "passed".**

---

## 6. Files and read-only statement

| Path | Use |
|---|---|
| `plans/work-p6-c3-prep-final-recheck-fix3-s24.md` | This fix3 (new; only file written) |
| `plans/review-p6-c3-prep-final-recheck-fix2-s24.md` | Governing review (3 RCs) |
| `plans/work-p6-c3-prep-final-recheck-fix2-s24.md`, `...-fix-s24.md`, `...-recheck-s24.md`, `plans/review-p6-c3-prep-final-recheck-s24.md`, `plans/review-p6-c3-prep-final-recheck-fix-s24.md` | Predecessor recheck/fixes and reviews, read only |
| `plans/phase6-c3-prep-fix-s24.md`, `plans/review-phase6-c3-prep-fix-s24.md` | Approved prep and review |
| `plans/work-p6-c3-live-inventory-final-fix-s24.md` | Approved baseline (08:17:40Z) |
| `plans/work-p6-c3-recount-fix-s24.md` | Old-filter predicate and disposition vocabulary |
| `plans/phase6-c3-execution-checklist-s24.md` | Authoritative LIVE-set exclusions |
| `decisions.md` | D-003 hold |

Read-only: no source/test/evidence/plan/config edit, no file move, no `git mv`, no Git
mutation, no benchmark, no network or credential action. This fix3 supersedes fix2 where they
differ; the completion report cites this file.

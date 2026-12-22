# WORK — P6-C3 live inventory (final, session 24)

**Task:** P6-C3-LIVE-INVENTORY-FINAL (s24 retry) — fresh read-only census of
`plans/` (top-level counts, tracked/untracked, archive collisions,
review-to-work pairing, UTC timestamp), written to
`plans/work-p6-c3-live-inventory-final-s24.md`.

**Captured (UTC):** **2026-12-17T08:17:40Z**
**Branch / HEAD:** `phase5-parity` @ `64fae9b`
(`64fae9be3e4e729893fcbe87dc66d3e42e71062e`)
**Mode:** READ-ONLY. No moves, no Git-mutating commands, no benchmarks, no
edits to other files. This is the only file written.

## 1. Fresh census at 2026-12-17T08:17:40Z

All figures below are one point-in-time snapshot taken from `plans/` at the
stated UTC timestamp. Counts drift with concurrent agent writes; re-run the
script in §4 before any decision.

| Measure | Value at 2026-12-17T08:17:40Z |
|---|---|
| Top-level entries in `plans/` | **521** = 520 files + 1 directory (`archive`) |
| Top-level regular files | **520** = 519 `*.md` + 1 non-md (`.tmp-d10-plans-state.json`, tracked) |
| Top-level `plans/*.md` | **519** |
| Tracked / untracked among `plans/*.md` | **189 tracked / 330 untracked** |
| Tracked / untracked among all top-level files | **190 tracked / 330 untracked** |
| Top-level `review-*.md` | **224** (99 tracked / 125 untracked) |
| Top-level `work-*.md` | **156** (0 tracked / 156 untracked) |
| Old-filter regeneration list (prep §2.1 command) | **507** (181 tracked / 326 untracked); live set excluded = **12** |
| `plans/archive/` entries | **1** (`CONSOLIDATION-SUMMARY.md`) |
| Archive name collisions — all top-level `*.md` | **0** |
| Archive name collisions — old-filter list | **0** |
| Review-to-work exact-name pairs | **69** matched pairs; **155** orphan reviews; **87** orphan works |
| Reviews mentioning any `plans/work-*.md` | **62**; **42** mention their exact expected partner; **1** dangling reference (`review-phase6-merge-map-fix5-s24.md` → `work-phase6-merge-map-fix5-s24.md`, absent) |

**Drift and self-exclusion:** this report file is written **after** the
08:17:40Z snapshot and is **not included** in the figures above; its creation
adds one more top-level `*.md` (a `work-*` file) and changes the pairing/count
figures. Concurrent writers were already adding files during verification: a
follow-up `git ls-files --others --exclude-standard -- 'plans/*.md' | wc -l`
immediately after capture read **331** untracked markdown files (vs 330 at the
snapshot). Historical comparisons only: the approved recount fix recorded
427→429 top-level `plans/*.md` at 07:45–07:46Z, and its review recorded 469
markdown / 280 untracked at 07:59Z; those are historical, not current. The
figures in §1 are the fresh census for this task.

**No approval / no moves:** no move list is approved here. Per the approved
`plans/work-p6-c3-recount-fix-s24.md` §2, the old filename filter is a census
aid, not move authorization; the disposition vocabulary is `KEEP LIVE`,
`ARCHIVE CANDIDATE`, `DEFER/USER-GATED`, with **0 approved archive candidates**
today. Every unresolved file remains held. The collision counts above are
reported for both all top-level markdown and the old-filter set; a collision
found at execution time means stop.

## 2. Review-to-work pairing (method and gaps)

Pairing is by exact filename stem: `review-<stem>.md` is expected to pair with
`work-<stem>.md` (prefix swap only; no fuzzy suffix normalization). At the
snapshot:

- **69** review files have their exact `work-*` partner; **155** reviews have
  no exact-name work partner; **87** work files have no exact-name review
  partner. Totals reconcile: 224 reviews = 69 paired + 155 orphan; 156 works =
  69 paired + 87 orphan.
- Content cross-check: **62** reviews mention at least one `plans/work-*.md`
  path; **42** mention their exact expected partner file. **One** review has a
  dangling work reference at capture:
  `plans/review-phase6-merge-map-fix5-s24.md` mentions
  `plans/work-phase6-merge-map-fix5-s24.md`, which is absent from `plans/`.
- First few unmatched samples (not exhaustive; regenerate with §4): orphan
  reviews include `review-a37-provenance-check.md`,
  `review-d13-lazy-imports-20261212 2.md`, `review-d13-lazy-imports-20261212.md`,
  `review-e6-runbook.md`, `review-exit-audit-promotion-mac2-20261212.md`;
  orphan works include `work-c12-audit.md`, `work-golden-drift-fix.md`,
  `work-link-check-session21.md`, `work-p5-advisory-recheck-s24.md`,
  `work-p5-c1-c2-c3-final-package-s24.md`.

Pairing is informational only; no review or work file was renamed, moved,
deleted, or edited.

## 3. Live set (12) and old-filter candidate composition

Live set kept by the prep §2.1 exclusions (12 files):
`phase-plan.md`, `phase-plan-r5.md`, `phase6-execution-plan.md`,
`phase6-docs-consolidation-plan.md`, `phase6-ops-docs.md`,
`phase6-dryrun-path-audit.md`, `phase6-readiness-s23.md`,
`phase6-c2-rulings-brief.md`, `phase6-c3-prep-s23.md`,
`stale-claims-inventory.md`, `stale-claims-recheck.md`,
`readme-link-check-20261212.md`.

Disjoint composition of the 507 old-filter regeneration entries at capture
(using the script in §4): `review-*` **224**, `work-*` **156**, `phase6-*`
**48**, other `phase*` (non-`phase6-`) **62**, other prefixes **17**; total
**507**. These are census buckets only, not a disposition or move list.

## 4. Reproducible read-only census script

Run from `/home/node/work/memdio`. It writes nothing; it reads the `plans/`
directory, `plans/archive/`, and the git index/untracked list. A later run will
show different counts because the worktree is shared and continues to drift.

```python
import datetime, fnmatch, pathlib, re, subprocess

root = pathlib.Path('/home/node/work/memdio')
plans = root / 'plans'
print('captured_at_utc', datetime.datetime.now(datetime.timezone.utc)
      .strftime('%Y-%m-%dT%H:%M:%SZ'))
entries = sorted(p.name for p in plans.iterdir())
files = sorted(p.name for p in plans.iterdir() if p.is_file())
md = sorted(f for f in files if f.endswith('.md'))
nonmd = sorted(f for f in files if not f.endswith('.md'))
dirs = sorted(f for f in entries if (plans / f).is_dir())

tracked = set()
raw = subprocess.check_output(['git', '-C', str(root), 'ls-files', '-z', '--', 'plans'])
for item in raw.split(b'\0'):
    if item.startswith(b'plans/'):
        rel = item[len(b'plans/'):].decode('utf-8', 'surrogateescape')
        if '/' not in rel:
            tracked.add(rel)

live_exclusions = {
    'phase-plan.md', 'phase-plan-r5.md', 'phase6-execution-plan.md',
    'phase6-docs-consolidation-plan.md', 'phase6-ops-docs.md',
    'phase6-dryrun-path-audit.md', 'phase6-readiness-s23.md',
    'phase6-c2-rulings-brief.md', 'phase6-c3-prep-s23.md',
}
def is_candidate(f):
    if not f.endswith('.md') or f in live_exclusions:
        return False
    return not (fnmatch.fnmatch(f, 'stale-claims-*.md') or
                fnmatch.fnmatch(f, 'readme-link-check-*.md'))

cand = sorted(f for f in md if is_candidate(f))
live = sorted(set(md) - set(cand))
archive = sorted(p.name for p in (plans / 'archive').iterdir())
coll_md = sorted(set(md) & set(archive))
coll_cand = sorted(set(cand) & set(archive))

def split(lst):
    t = sum(f in tracked for f in lst)
    return t, len(lst) - t

reviews = sorted(f for f in md if f.startswith('review-'))
works = sorted(f for f in md if f.startswith('work-'))
work_set, review_set = set(works), set(reviews)
paired_reviews = [f for f in reviews if 'work-' + f[len('review-'):] in work_set]
orphan_reviews = [f for f in reviews if 'work-' + f[len('review-'):] not in work_set]
orphan_works = [f for f in works if 'review-' + f[len('work-'):] not in review_set]

work_re = re.compile(r'plans/(work-[^\s`\)\]"\']+\.md)')
ref_reviews = exact_ref = 0
dangling = []
for r in reviews:
    text = (plans / r).read_text(encoding='utf-8', errors='replace')
    refs = sorted(set(work_re.findall(text)))
    if refs:
        ref_reviews += 1
    if 'work-' + r[len('review-'):] in refs:
        exact_ref += 1
    dangling += [(r, w) for w in refs if w not in work_set]

phase6 = [f for f in cand if f.startswith('phase6-')]
phase_other = [f for f in cand if f.startswith('phase') and not f.startswith('phase6-')]
other = [f for f in cand if not f.startswith(('review-', 'work-', 'phase'))]

print('top_entries', len(entries), 'dirs', dirs)
print('top_files', len(files), 'md', len(md), 'nonmd', nonmd)
print('md_tracked_untracked', split(md))
print('all_files_tracked_untracked', split(files))
print('old_filter_candidates', len(cand), 'tracked_untracked', split(cand), 'live', len(live))
print('reviews', len(reviews), 'tracked_untracked', split(reviews))
print('works', len(works), 'tracked_untracked', split(works))
print('archive', len(archive), archive)
print('collisions_all_md', len(coll_md), coll_md)
print('collisions_candidates', len(coll_cand), coll_cand)
print('pair_exact', len(paired_reviews), 'orphan_reviews', len(orphan_reviews),
      'orphan_works', len(orphan_works))
print('review_mentions_work', ref_reviews, 'exact_ref_in_content', exact_ref,
      'dangling_work_refs', len(dangling), dangling[:5])
print('cand_composition', {'review': len([f for f in cand if f.startswith('review-')]),
                           'work': len([f for f in cand if f.startswith('work-')]),
                           'phase6': len(phase6), 'phase_other': len(phase_other),
                           'other': len(other)})
```

## 5. Read-only compliance

- No file moves, no `git mv`, no edits outside this report, no Git-mutating
  commands, no benchmarks.
- Read-only inputs only: `plans/` listing, `plans/archive/` listing, git index
  via `git ls-files`, and review-document text for the pairing cross-check.
- No approval of any archive candidate; C3 remains NOT READY pending a
  per-file reviewed disposition and a fresh collision check.

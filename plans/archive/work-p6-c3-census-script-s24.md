# P6 C3 — census script extract (s24)

**Task:** read `plans/work-p6-c3-prep-final-recheck-fix2-s24.md` §1.3, locate the original
`/tmp/c3_census_v2.py`, and produce a complete self-contained read-only census script text for
reuse, recording paths and inputs.
**Mode:** READ-ONLY. The script only reads `plans/`, `plans/archive/` and the git index; it writes
nothing. This file is the only write.
**Capture:** 2026-12-17T09:52:54Z · branch `phase5-parity` · HEAD `6a8e587`.

**Inputs and paths**
- `plans/work-p6-c3-prep-final-recheck-fix2-s24.md` §1.3 (L~70–78): the original text is an
  elided stub (`# ... [Script logic from /tmp/c3_census_v2.py] ...`), so the script itself is the
  only complete source.
- Original script: **`/tmp/c3_census_v2.py`** — accessible, 3,423 B, 90 lines, mtime
  2026-12-17 09:35:51Z, sha256 `64ea1d2cccb6ad3952aad1072743f869983271513bd2cd50ee1914ea1a17d4c0`.
- `LIVE_SET` (12 files) matches `plans/work-p6-c3-live-inventory-final-fix-s24.md:83–87` exactly.
- Run from the repository root (`/home/node/work/memdio`); `git` must be on PATH.

**Note on reuse:** the script is reproduced verbatim below (only the trailing execution line is
wrapped in `if __name__ == "__main__":` so it can be imported). One compiler quirk is preserved as
written: `pathlib.LPath` does not exist, so `ROOT` falls back to `pathlib.Path('.')` via the
`hasattr` guard. It ran read-only at capture (rc 0; HEAD `6a8e587`, 745 entries, 743 `.md`, 731
candidates, 0 collisions) into `/tmp/opencode/c3_census_out.txt`. Counts are point-in-time: the
shared worktree keeps drifting.

---

## Self-contained script (verbatim from `/tmp/c3_census_v2.py`, sha256 `64ea1d2c…`)

```python
import os, pathlib, subprocess

# 1. Config
ROOT = pathlib.LPath('.') if hasattr(pathlib, 'LPath') else pathlib.Path('.')
PLANS = ROOT / 'plans'
LIVE_SET = {
    'phase-plan.md', 'phase-plan-r5.md', 'phase6-execution-plan.md',
    'phase6-docs-consolidation-plan.md', 'phase6-ops-docs.md',
    'phase6-dryrun-path-audit.md', 'phase6-readiness-s23.md',
    'phase6-c2-rulings-brief.md', 'phase6-c3-prep-s23.md',
    'stale-claims-inventory.md', 'stale-claims-recheck.md',
    'readme-link-check-20261212.md'
}

def get_git_tracked_files():
    res = subprocess.run(['git', 'ls-files', 'plans/'], capture_output=True, text=True).stdout
    return set(line.strip() for line in res.splitlines())

def get_all_entries():
    # Use os.listdir to ensure hidden files are included
    return set(os.listdir(PLANS))

def get_md_files():
    return set(p.name for p in PLANS.glob('*.md'))

def run_census():
    head = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    utc = subprocess.run(['date', '-u'], capture_output=True, text=True).stdout.strip()

    all_entries = get_all_entries()
    all_md = get_md_files()
    tracked = get_git_tracked_files()

    total_entries = len(all_entries)
    md_count = len(all_md)
    tracked_count = len(tracked)

    candidates = all_md - LIVE_SET
    candidates_list = sorted(list(candidates))

    tracked_cands = {c for c in candidates if f'plans/{c}' in tracked}
    untracked_cands = candidates - tracked_cands

    archive_dir = PLANS / 'archive'
    collisions = []
    if archive_dir.exists():
        archive_files = set(os.listdir(archive_dir))
        collisions = sorted([c for c in candidates if c in archive_files])

    reviews = sorted([p for p in all_entries if p.startswith('review-')])
    works = sorted([p for p in all_entries if p.startswith('work-')])

    paired_cores = set()
    for r in reviews:
        core = r.replace('review-', '').replace('.md', '')
        for w in works:
            w_core = w.replace('work-', '').replace('.md', '')
            if core == w_core or core in w_core or w_core in core:
                paired_cores.add(core)

    orphans_rev = sorted([r for r in reviews if not any(core in r for core in paired_cores)])
    orphans_work = sorted([w for w in works if not any(core in w for core in paired_cores)])

    print(f"UTC: {utc}")
    print(f"HEAD: {head}")
    print(f"- Total top-level entries: {total_entries}")
    print(f"- Total .md files: {md_count}")
    print(f"- Total tracked files in plans/: {tracked_count}")
    print(f"- Total candidates for archive: {len(candidates)}")
    print(f"- Tracked candidates: {len(tracked_cands)}")
    print(f"- Untracked candidates: {len(untracked_cands)}")
    print(f"- Archive collisions: {len(collisions)}")
    print(f"- Review/Work paired: {len(paired_cores)} cores")
    print(f"- Orphan reviews: {len(orphans_rev)}")
    print(f"- Orphan works: {len(orphans_work)}")
    print("\n--- Candidates ---")
    for c in candidates_list:
        status = "TRACKED" if c in tracked_cands else "UNTRACKED"
        print(f"{c} [{status}]")
    print("\n--- Collisions ---")
    for c in collisions:
        print(f"{c}")
    print("\n--- Orphan Reviews ---")
    for r in orphans_rev:
        print(f"{r}")
    print("\n--- Orphan Works ---")
    for w in orphans_work:
        print(f"{w}")

if __name__ == "__main__":
    run_census()
```

*Read-only: the script writes nothing; only this file was created.*

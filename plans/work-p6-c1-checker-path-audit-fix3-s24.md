# P6 C1 Checker Path Audit — Fix 3 Recheck (s24)

**Task:** address both `CHANGES_REQUESTED` items in
`plans/review-p6-c1-checker-path-audit-fix2-recheck-s24.md` concerning the all-status checker
finding scan and the inconsistent historical plain-text mention count.

**Mode:** Read-only inspection and one local call to the existing checker function. No checker,
source, plan, evidence, or Git state was modified. No benchmark was run.

## 1. All-status checked-target scan

The prior fix2's JSON `broken`-only query was insufficient to support a claim of zero checked links:
it omitted OK and WARN findings. Replaced that proof here with a direct call to the checker's
`check_root` API and inspected the `target` of every returned finding, regardless of status.

**Capture:** `2026-12-17T11:43:18Z`, HEAD `e1b9066`. Scope is the repository root as it existed at
that capture. The exact read-only command was:

```sh
python3 - <<'PY'
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import sys
root = Path('.').resolve()
names = ('IMPLEMENTATION_PLAN.md', 'MVP_PLAN.md',
         'memdio-complete-plan.md', 'progress-checklist.md')
sys.path.insert(0, str(root / 'scripts'))
import check_relative_links
result = check_relative_links.check_root(root)
matched = [f for f in result.findings if any(n in f.target for n in names)]
print('utc=' + datetime.now(timezone.utc).isoformat(timespec='seconds'))
print(f'scanned_files={result.scanned_files} total_targets={result.total_targets} '
      f'ok={result.ok} warn={result.warn} fail={result.fail}')
print('matched=' + str(len(matched)))
print('matched_by_status=' + repr(dict(sorted(
    Counter(f.status for f in matched).items()))))
for f in matched:
    print(f'{f.status}\t{f.path}:{f.line}\t{f.target}')
PY
```

Observed at that capture: **2,428 Markdown files, 890 total targets, 531 OK, 0 WARN, 359 FAIL**;
`matched=0`, with no matched findings in any status. Here “match” means the checker's parsed
finding `target` contains one of the four filename strings. This is evidence only for that
time-bounded root scan and matching rule; it does not predict links added by future C1 moves or
edits. The prior broken-only JSON query is not used as proof.

## 2. Historical mention count correction

The fix2 says the review-time mention count was eight, but its enumerated list contains two
inventory documents plus eight additional documents: ten entries. The earlier review also asserts
eight without reconciling that enumeration. No saved output establishing the exact historical set
or count was located in the reviewed audit/review material. Therefore the exact historical count is
**unknown**; the incompatible “eight” assertion and ten-item list are preserved only as a
documented inconsistency, not resolved by guesswork.

A new, reproducible plain-text scan was run at `2026-12-17T11:43:18Z`, HEAD `e1b9066`, before this
fix3 note was created. It examines `*.md` files under the repository root, excluding
`phase5-results/**` and `.venv` paths, and counts each file containing all four filename strings
anywhere in its text (including prose, code examples, and tables). It found **30 files**. This is a
current-scan count, not the historical review-time count and not a count of checker-parsed links.
The command was:

```sh
python3 - <<'PY'
from pathlib import Path
names = ('IMPLEMENTATION_PLAN.md', 'MVP_PLAN.md',
         'memdio-complete-plan.md', 'progress-checklist.md')
for p in sorted(Path('.').rglob('*.md')):
    rel = p.as_posix()
    if rel.startswith('phase5-results/') or rel.startswith('.venv') or '/.venv' in rel:
        continue
    text = p.read_text(errors='ignore')
    if all(n in text for n in names):
        print(rel)
PY
```

This mention scan is deliberately separate from the checker finding scan above: plain-text
mentions, examples, and code spans do not establish that the checker parsed a link.

## Disposition

Both required changes are addressed: the zero-target statement now has a scoped, timestamped
all-status `check_root` method and result, and the unsupported historical mention count is marked
unknown while the newer count is explicitly scoped to its reproducible capture. The read-only
result does not authorize or assess future C1 file moves.

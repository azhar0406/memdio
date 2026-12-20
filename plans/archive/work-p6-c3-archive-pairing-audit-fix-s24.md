# P6 C3 Archive Pairing Audit — Fix (s24)

**Task:** address the three required findings in
`plans/review-work-p6-c3-archive-pairing-audit-s24.md`: correct the pairing census, classify the
nine historical leads accurately, and preserve the full protected-control prerequisites.

**Mode:** Read-only inventory and checker inspection. No files were moved, renamed, or edited other
than writing this report; no Git metadata was changed. No benchmark was run. Counts below are
time-bounded observations, not move authorization or a future baseline.

## 1. Corrected exact-pair census

The old audit's 178 “exact pairs” and 172/209 orphan totals are withdrawn. They are not supported by
the fix3 exact-prefix pairing rule. The superseded `plans/work-p6-c3-census-script-s24.md` uses
substring matches and substring orphan tests (§§3–4); those figures must not be described as exact
stem pairs. The old `878` figure is also withdrawn as an archive-candidate count: subtracting a
12-name live exclusion defines only a **census scope**, a superset that includes protected,
unreviewed, and in-flight files—not a set approved or identified for archival.

### Reproduction and scope

I reproduced the literal 12-name live-exclusion scope and exact pairing definitions from
`plans/work-p6-c3-prep-final-recheck-fix3-s24.md` §§2–3 (not the substring algorithm). The relevant
script identity is the `scope_stats` implementation at lines 254–280: top-level regular Markdown
files only; exact case-sensitive `review-<same remainder>.md` ↔ `work-<same remainder>.md`; tracked,
untracked, ignored, and unexplained sets from top-level `git ls-files` enumeration; collisions by
exact basename against `plans/archive/`. The one-off read-only Python reproduction used
`Path.iterdir()` for top-level regular Markdown files and `git ls-files -z`,
`git ls-files --others --exclude-standard -z`, and
`git ls-files --others --ignored --exclude-standard -z` for classification.

The reproduction command shape (run from repository root) was:

```python
from pathlib import Path
import hashlib, subprocess
P = Path('plans')
LIVE_SET = {
    'phase-plan.md', 'phase-plan-r5.md', 'phase6-execution-plan.md',
    'phase6-docs-consolidation-plan.md', 'phase6-ops-docs.md',
    'phase6-dryrun-path-audit.md', 'phase6-readiness-s23.md',
    'phase6-c2-rulings-brief.md', 'phase6-c3-prep-s23.md',
    'stale-claims-inventory.md', 'stale-claims-recheck.md',
    'readme-link-check-20261212.md',
}
def top(args):
    b = subprocess.check_output(['git', *args, '-z', '--', 'plans'])
    return {x.decode('utf-8', 'surrogateescape')[6:] for x in b.split(b'\0')
            if x.startswith(b'plans/') and b'/' not in x[6:]}
tracked = top(['ls-files'])
untracked = top(['ls-files', '--others', '--exclude-standard'])
ignored = top(['ls-files', '--others', '--ignored', '--exclude-standard'])
md = {p.name for p in P.iterdir()
      if p.is_file() and not p.is_symlink() and p.name.endswith('.md')}
s = md - LIVE_SET
reviews = {n for n in s if n.startswith('review-')}
works = {n for n in s if n.startswith('work-')}
pr = {r for r in reviews if 'work-' + r[7:] in s}
pw = {w for w in works if 'review-' + w[5:] in s}
archive = {p.name for p in (P / 'archive').iterdir()}
print(len(s), len(s & tracked), len(s & untracked), len(s & ignored),
      len(s - tracked - untracked - ignored))
print(len(reviews), len(pr), len(reviews - pr), len(works), len(pw),
      len(works - pw), len(s & archive))
print(hashlib.sha256(('\n'.join(sorted(s)) + '\n').encode()).hexdigest())
```

**Fresh capture:** `2026-12-17T11:45:57Z`, full HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Scope is immediate children of `plans/` that are
regular, non-symlink `.md` files, minus the exact 12 basenames in the fix3 `LIVE_SET`. No recursive
subdirectory files are included. The worktree can change concurrently; the figures describe only
the observed capture.

| Measure | Fresh live-exclusion scope |
|---|---:|
| Scope files | **941** |
| Tracked / untracked / ignored / unexplained | **889 / 52 / 0 / 0** |
| `review-*.md` files | 366 |
| Exact paired reviews (= paired works) | **132** |
| Orphan reviews | **234** |
| `work-*.md` files | 432 |
| Orphan works | **300** |
| Exact-basename collisions with immediate `plans/archive/` entries | **0** |
| SHA-256 of sorted scope basenames, newline-terminated | `22990f43692a4c0fe3cb9fae912a32017773c1794f56926c894e317206254a71` |

Pair identities reconcile: 132 paired reviews + 234 orphan reviews = 366 reviews; 132 paired
works + 300 orphan works = 432 works. Zero collisions is only a point-in-time pathname check; it
does not approve any item for movement.

For comparison, the requested review reports its independent read-only run of the fix3 embedded
census at `2026-12-17T11:34:36Z`, HEAD `e1b9066`: 895 files, 889 tracked, 6 untracked, 0 ignored,
132 exact pairs, 224 orphan reviews, 266 orphan works, and 0 collisions. These are valid figures
for that earlier capture and its identical 12-name scope, not the later 11:45:57Z worktree. The
scope grew by 46 files between those observations (46 untracked net); the later exact counts are
reported above. Neither observation is a stable baseline. The approved fix3 report also documents
that no saved baseline path set exists for a member-by-member historical comparison; its earlier
counts are net-drift/time-bounded evidence only.

## 2. Nine historical leads — correct category and per-file checks

Only names beginning `review-` or `work-` enter the exact-prefix pairing inventory. Eight of the
nine leads do not have either prefix, so they are **non-pair-category historical leads**, not orphan
reviews and not exact-pair inventory entries. The ninth,
`review-phase3-ci-matrix-analysis-20261212.md`, is a `review-` file and has no exact corresponding
`work-phase3-ci-matrix-analysis-20261212.md` in the current live-exclusion scope; it is an orphan
review for this capture.

The following individual check is scoped to the same fresh capture/HEAD above. “Checked targets”
counts findings from `check_relative_links.check_root(root)` whose parsed target contains that
exact basename, across all statuses. All listed findings were `ok`; these are existing inbound
checked relative links and therefore a reason to retain reference handling in any separately
authorized future disposition. Zero findings does not establish absence of prose references or
other reference forms. The check does not itself authorize a move.

| Historical lead | Exists | Pair category in live scope | Current parsed checker targets | Disposition |
|---|---:|---|---:|---|
| `e6-acceptance-checklist.md` | Yes | Non-pair-category | 4 (`ok`) | Historical lead only; owner review and individual signed disposition required. |
| `e6-verify-completion.md` | Yes | Non-pair-category | 0 | Historical lead only; owner review and individual signed disposition required. |
| `phase3-abi3-decision.md` | Yes | Non-pair-category | 0 | Historical lead only; owner review and individual signed disposition required. |
| `phase3-linux-targets.md` | Yes | Non-pair-category | 4 (`ok`) | Historical lead only; owner review and individual signed disposition required. |
| `phase3-wheel-matrix.md` | Yes | Non-pair-category | 36 (`ok`) | Historical lead only; owner review and individual signed disposition required. |
| `phase4-orchestration-spec.md` | Yes | Non-pair-category | 0 | Historical lead only; owner review and individual signed disposition required. |
| `phase4-runbook-mac.md` | Yes | Non-pair-category | 24 (`ok`) | Historical lead only; owner review and individual signed disposition required. |
| `release-cut-workflow.md` | Yes | Non-pair-category | 4 (`ok`) | Historical lead only; **C7 dependency hold**—do not archive absent C7 owner review; individual signed disposition also required. |
| `review-phase3-ci-matrix-analysis-20261212.md` | Yes | Orphan review; no exact work partner | 0 | Historical lead only; owner review and individual signed disposition required. |

The current checker figures are not the earlier review-time reference findings, and they do not
replace per-file review of purpose, owner, incoming/outgoing references, protected status, and a
signed disposition. None of the nine is approved to move. In particular,
`release-cut-workflow.md` remains a C7 sibling input on hold.

The reference-count method was `check_relative_links.check_root(Path('.').resolve())`, followed by
counting every returned finding whose `target` contains that row's exact basename, regardless of
status. The counts shown are all `ok`; no broken/warning match appeared in this scan. Prose-only
mentions are not checker findings.

## 3. Protected-control prerequisites and ordering

Control files remain live at their present paths. Reclassification is prohibited until **both** of
the following have been completed in order:

1. A replacement has been authored and reviewed.
2. A formal reference-update plan has been approved **and executed**; execution of that approved
   plan must occur before any control is reclassified.

Approval alone is not enough, and the reference-update plan is not a post-move follow-up. This
ordering is required by `plans/phase6-c3-execution-plan-draft-s24.md:122–135` and
`plans/work-p6-c3-prep-final-recheck-fix3-s24.md:335–340`.

The protected group includes `phase6-docs-merge-map.md`, `phase6-chunk-precheck.md`,
`phase6-user-gated-items.md`, `phase6-c2-rulings-brief.md`, and current Phase 6 execution, ops,
dry-run, readiness, and C3–C6 preparation records. This audit does not establish that either
prerequisite has been met for any control, and authorizes no control reclassification. Other plan,
index, decision, and README files likewise require their owner and governing review to classify
them explicitly.

## 4. Disposition and constraints

- No archive candidates are approved. C3 remains **BLOCKED** pending per-file reviewed/signed
  dispositions and separate formal execution authorization.
- Pair membership is not an instruction to move a review and work artifact together: each member
  requires explicit disposition and reference handling. No glob/filter-generated move lists,
  unapproved content edits, link rewrites, or filename workarounds are authorized.
- Stop if a destination collision is found at approval or execution time, regardless of this
  capture's zero-collision result.
- This report writes no archival changes and makes no move authorization. The shared worktree may
  drift; recensus and reclassification are required before any separately authorized action.

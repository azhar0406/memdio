# P6 C1 checker verdict conflict — analysis (s24)

**Task:** compare `plans/review-p6-c1-checker-path-audit-fix2-s24.md` (APPROVED, 09:21Z) with
`plans/review-p6-c1-checker-path-audit-fix2-recheck-s24.md` (CHANGES_REQUESTED, 09:28Z),
and list the conflicting findings, the issues that remain, and the exact read-only evidence
that reconciles them.
**Mode:** READ-ONLY. This file is the only write. No source, plan, evidence or Git edit; no
tests or benchmarks. The only non-read commands were two read-only runs of the repo's own
link checker (CLI JSON under `/tmp/opencode/`, and an in-process `check_root` filter).
**Capture:** 2026-12-17T09:58–10:02Z, branch `phase5-parity`, HEAD
`868db9a` (shared worktree; HEAD moved during the work).

---

## 1. Timeline and which verdict governs

| Time (UTC) | Artifact | Verdict |
|---|---|---|
| 08:54 | `review-p6-c1-checker-path-audit-fix-s24.md` | CHANGES_REQUESTED (2 defects: header, mention count) |
| 09:00 | `work-p6-c1-checker-path-audit-fix2-s24.md` | fix under discussion |
| 09:13 | `review-p6-c1-checker-path-audit-fix-recheck-s24.md` | CHANGES_REQUESTED (header, reproducible link method) |
| **09:21** | **`review-p6-c1-checker-path-audit-fix2-s24.md`** | **APPROVED** |
| **09:28** | **`review-p6-c1-checker-path-audit-fix2-recheck-s24.md`** | **CHANGES_REQUESTED** |

No later review of fix2 and no fix3 exists on disk at capture. The 09:28 recheck is therefore
the **operative verdict**; the 09:21 approval is superseded in time. This is a genuine verdict
conflict, not two reviewers of different objects: both read the same 09:00 fix2 file.

The substantive audit conclusions (header separation, no-effect scoping, tracked-file
correction, 890/531/0/359 baseline) are **not** in conflict. The conflict is about **fix2's own
evidence**: whether its cited proof covers OK links, and whether its historical mention count is
internally consistent.

---

## 2. Conflicting findings

### CF1 — Does fix2's zero-link proof cover successful (OK) targets?

| Side | Claim | Textual basis |
|---|---|---|
| **APPROVED 09:21** | "Central claim verified independently"; the reviewer wrote its own fence-aware parser and found 0 real link-shaped references outside snapshots, "confirming the … claim including the OK side the reviews asked about". No required changes. | review, "Defect 2" bullets |
| **RECHECK 09:28** | fix2's cited proof "still inspects only broken findings". A `broken`-only JSON query cannot establish that an existing OK link does not point at one of the four files. Require the exact method/scope over **all** findings (OK/WARN/FAIL), with timestamp and results; keep the claim to that scan. The mention-count command does not perform it. | recheck RC1; fix2 :53–60 |

**Which is textually correct:** the recheck. fix2 :53–56 says "there are **zero checker
findings** naming the four files in a fresh run … → **0 broken findings** whose target
contains …". The cited evidence is broken-only. The CLI JSON writer emits only `broken` and
`warnings` arrays (keys: `broken, fail, ok, root, scanned_files, total_targets, warn, warnings`
— `ok` is a count, not a finding list), so the cited command cannot inspect OK targets at all.

**Why both can be "right":** the 09:21 reviewer did not rely on fix2's evidence; it ran an
independent all-Markdown parser and separately corroborated the conclusion. That corroboration
makes the **underlying claim** credible, but it does not make fix2's **documented method**
sufficient — which is what the recheck requires.

### CF2 — The historical mention count: "eight" vs the enumerated list

| Side | Claim | Textual basis |
|---|---|---|
| **APPROVED 09:21** | "Fix2 withdraws the fixed number entirely and replaces it with a reproducible Python command"; the reviewer reran it and got 23 files (22 at `c53a224`), confirming the count drifts. | review, Defect 2 |
| **RECHECK 09:28** | fix2 says "eight" at review time but lists **two inventory files plus eight other files = ten**, and the cited 08:54 review has the same arithmetic inconsistency. Reconstruct from saved evidence or mark the exact historical count unknown; keep newer counts time-scoped. | recheck RC2; fix2 :32–39 |

**Which is textually correct:** the recheck. fix2 :33 says "At review time it was eight" and
:34–37 enumerates ten paths. The 08:54 review (`:38–44`) contains the same "eight" + ten-path
enumeration, so fix2 inherited the error rather than introducing it.

**Additional defect neither review names:** the fix2 command (:42–51) requires the four names
**with the `.md` suffix**. At least one file in fix2's own list
(`plans/work-phase6-merge-map-fix3-s24.md`) spells them only as a brace expansion,
`{IMPLEMENTATION_PLAN,MVP_PLAN,memdio-complete-plan,progress-checklist}.md`, so the command
does **not** match it while the bare-name list does. The "use the command, not a number"
principle is right, but the command's predicate must be stated (suffix vs bare; all-four vs
any-one) or it silently changes the count.

### CF3 — Count drift (not a substantive conflict)

- fix2: 22 files at `c53a224` (reconstructed below: **22** tracked files under the exact
  all-four `.md` predicate — matches).
- 09:21 approval: 23 at its run (working tree, likely one untracked new plan).
- Live 10:00Z: **25** under the same predicate.
These are time-scoped snapshots, not disagreements; both reviews treat counts as drifting.

### CF4 — Verdict authority

The 09:21 approval says "No required changes"; the 09:28 recheck raises two required changes.
Because the recheck is later and addresses the same object, it governs. The approval's
independent verification remains useful corroboration but cannot be cited as fix2's evidence.

---

## 3. What is not in conflict (both reviews agree)

- **Defect 1 (header) is MET:** the contradictory "`64fae9b` + post-`dfdef82`" line is
  withdrawn; fix2 separates the 08:26/`64fae9b` capture from later post-`dfdef82` work and
  stamps `c53a224`.
- **The 09:13 requirement to make the mention evidence reproducible** is met in form (a
  command replaces the fixed "two files"), even though the count sentence is wrong.
- **No-effect answer unchanged:** the no-effect claim is scoped to root `README.md`; C1's new
  `docs/README.md` plus four `git mv`s can affect the checker and need post-execution
  verification.
- **Baseline:** 890 targets, OK 531 / WARN 0 / FAIL 359; Markdown file count drifts.
- **Tracking correction:** contributors tracked after `dfdef82`.
- **Underlying zero-link conclusion:** independently reproducible (see §5), despite the
  defective citation.

---

## 4. Issues that remain (as of 10:02Z)

| # | Issue | Status | Owner action |
|---|---|---|---|
| **O1** | fix2 :53–60 cites a broken-only query for a claim that must cover OK links. | **OPEN** — recheck RC1 unsatisfied in the document | fix3: replace with an all-status method + timestamp + result, or narrow the claim to broken-only and drop "zero checked Markdown links". |
| **O2** | fix2 :32–39's "eight" contradicts its own ten-path list; the 08:54 review has the same inconsistency; no saved scan evidence exists. | **OPEN** — recheck RC2 unsatisfied | fix3: state the exact historical count is unknown (no retained evidence) and report the cited review's arithmetic inconsistency; keep new counts time-scoped. |
| **O3** | The mention command's predicate (`.md` suffix, all-four) misses brace-expanded name lists, including one file fix2 itself lists. | **OPEN** — not raised by either review | fix3: state the predicate, or add a bare-name variant; do not mix predicates between the historical and current counts. |
| **O4** | The 09:21 reviewer's independent parser is not retained as an artifact; only its prose result exists. | **INFO** — corroboration only | If cited, label it as reviewer corroboration, not fix2 evidence; a retained `/tmp` script is not durable evidence. |
| **O5** | Verdict ambiguity: two reviews of the same fix with opposite verdicts on disk. | **RESOLVED by time** — the 09:28 recheck governs | Record the operative verdict in fix3's header; no re-review of the approval needed. |

No source change, no C1 execution and no exception is implicated; this is a documentation/evidence fix.

---

## 5. Exact read-only evidence to reconcile

### 5.1 fix2's cited proof is broken-only (CF1)

```bash
sed -n '53,60p' plans/work-p6-c1-checker-path-audit-fix2-s24.md
# :55-56 says "0 broken findings whose target contains ..."
.venv/bin/python scripts/check_relative_links.py --root . --strict --json /tmp/opencode/c1-conflict.json
python3 -c "import json;print(sorted(json.load(open('/tmp/opencode/c1-conflict.json')).keys()))"
# ['broken','fail','ok','root','scanned_files','total_targets','warn','warnings']  ← no OK list
```

### 5.2 The all-status method the recheck asks for (reproduces the claim)

```bash
.venv/bin/python - <<'PY'
import sys
from pathlib import Path
sys.path.insert(0,'scripts')
import check_relative_links as c
r=c.check_root(Path('.').resolve())
names=('IMPLEMENTATION_PLAN','MVP_PLAN','memdio-complete-plan','progress-checklist')
hits=[f for f in r.findings if any(n in f.target for n in names)]
print(r.scanned_files, r.total_targets, r.ok, r.warn, r.fail, len(hits))
for f in hits: print(f.status, f.path, f.line, f.target)
PY
```

Observed at 10:00Z: `2260 890 531 0 359 0` — **0 findings with a name in `target`, across
all statuses** (0 OK, 0 WARN, 0 FAIL). This is the reconciliation evidence: it supports the
underlying claim and satisfies RC1's method, but it is not what fix2 cites.

Scope note: filtering `target` is the correct test for "links **to** the four files"; a
finding's `path` can contain a name merely because the linking file is an inventory/review
document, which is not an inbound link.

### 5.3 Historical mention count (CF2/O2)

No saved scan artifact exists. Reconstruct read-only:

```bash
# current working tree, exact fix2 predicate (all four with .md, excl phase5-results/.venv)
python3 - <<'PY'
import pathlib
names=('IMPLEMENTATION_PLAN.md','MVP_PLAN.md','memdio-complete-plan.md','progress-checklist.md')
print(sum(1 for p in pathlib.Path('.').rglob('*.md')
          if not str(p).startswith('phase5-results/') and '/.venv' not in str(p)
          and all(n in p.read_text(errors='ignore') for n in names)))
PY
# historical tree at the fix2 HEAD
git ls-tree -r --name-only c53a224 | grep '\.md$' | while read p; do
  git show "c53a224:$p" | grep -q 'IMPLEMENTATION_PLAN.md' || continue
  git show "c53a224:$p" | grep -q 'MVP_PLAN.md' || continue
  git show "c53a224:$p" | grep -q 'memdio-complete-plan.md' || continue
  git show "c53a224:$p" | grep -q 'progress-checklist.md' && echo "$p"
done | wc -l
```

Observed matrix (historical = mtime ≤ 08:54Z approximation; `c53a224` = tracked tree):

| Predicate | ≈08:54 | `c53a224` | live 10:00Z |
|---|---:|---:|---:|
| all four, `.md` suffix | 22 | **22** | **25** |
| all four, bare names | 24 | — | 28 |
| any one, `.md` suffix | 40 | — | 44 |
| any one, bare names | 42 | — | 47 |

None of these is **8** or **10**. The 08:54 review's list itself has ten paths, and one of them
(`work-phase6-merge-map-fix3-s24.md`) matches only under the bare/brace form (0 hits with the
`.md` suffix). Therefore: the "eight" cannot be reconstructed; the exact historical count is
**unknown**, and the cited review's arithmetic is internally inconsistent.

### 5.4 Timeline / operative-verdict check (CF4)

```bash
ls -l --time-style=+%H:%M plans/review-p6-c1-checker-path-audit-fix2-s24.md \
  plans/review-p6-c1-checker-path-audit-fix2-recheck-s24.md
# 09:21 vs 09:28
ls plans/*p6-c1-checker-path-audit*fix3* 2>&1   # none
git log --format='%h %ci %s' -6                  # HEAD chain around the reviews
```

### 5.5 Baseline (both reviews agree; use a timestamp)

```bash
.venv/bin/python scripts/check_relative_links.py --root . --strict
# 890 targets; OK=531 WARN=0 FAIL=359; exit 2; Markdown count drifts (2260 at 10:00Z)
```

---

## 6. What a fix3 needs (small, no audit change)

1. Replace the :53–60 sentence with either:
   - the all-status method of §5.2, its HEAD/timestamp and the observed result
     (`890 targets; 531 OK / 0 WARN / 359 FAIL; 0 findings with a name in target`), with the
     claim limited to that scan; **or**
   - an explicit narrowing to "0 broken findings" and removal of "zero checked Markdown
     links".
2. Replace the :32–39 historical sentence with: the exact historical count is unknown (no
   retained scan); the 08:54 review lists ten paths while calling it eight (and one listed
   path matches only under bare names); the reproducible current count is 25 at the fix3 HEAD
   under the stated predicate. State the predicate.
3. Header: cite the 09:28 recheck as the operative verdict, and keep the existing
   HEAD-stamped separation (both reviews agree it is fixed).
4. Optionally add the bare-name/brace note (O3), so the command's scope is honest.

No change to the no-effect answer, tracking correction or baseline is required by either
review.

---

## 7. Live facts at capture (recheck; do not copy forward)

- HEAD `868db9a` at 10:01Z; branch `phase5-parity`; shared worktree.
- fix2 (09:00Z, 3,920 B) says "eight" and lists 10 paths; :53–60 cites "0 broken findings".
- 09:21 review APPROVED; 09:28 recheck CHANGES_REQUESTED; no fix3 and no later review on disk.
- All-status `check_root`: 2,260 Markdown files, 890 targets, 531 OK / 0 WARN / 359 FAIL,
  **0 name-in-target findings**.
- CLI JSON exposes no OK finding list; only `broken`/`warnings` arrays plus counts.
- Mention counts: 22 (`c53a224`, all-four `.md`) / 25 live; 22/24/40/42 matrix is
  predicate-dependent; "eight" unsupported.
- No saved historical scan artifact found.

**Read-only confirmation:** only this analysis file was written; the checker wrote JSON under
`/tmp/opencode/`; no source, plan, evidence or Git state changed.